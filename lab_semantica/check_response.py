"""Confere uma resposta fornecida pelo usuário; não chama modelos."""

import argparse
import json
import subprocess
from dataclasses import asdict
from pathlib import Path

import duckdb

from lab_semantica.artifacts import canonical_json, sha256, write_artifacts
from lab_semantica.catalogue import CATALOGUE_PATH, load_catalogue
from lab_semantica.contracts import Response, timestamp
from lab_semantica.data import generate_dataset
from lab_semantica.database import connect, load_dataset
from lab_semantica.evaluation import evaluate
from lab_semantica.reference import reference_results
from lab_semantica.run import BlockedQuery, execute_response


def check_response(
    question_id: str,
    condition: str,
    response_path: Path,
    output: Path,
    docker_exe: str | None = None,
) -> dict[str, object]:
    question = next(
        (q for q in load_catalogue() if q.id == question_id and q.split == "evaluation"), None
    )
    if question is None:
        raise ValueError("Unknown evaluation question")
    if condition not in {"A", "B", "C"}:
        raise ValueError("Unknown condition")
    raw = response_path.read_bytes()
    if len(raw) > 65_536:
        raise ValueError("Response file exceeds 64 KiB")
    payload = json.loads(raw)
    output.mkdir(parents=True, exist_ok=False)
    dataset = generate_dataset(extra_orders=0)
    manifest = write_artifacts(dataset, output / "dataset", "fixed_contrasts", None, 0)
    attempted = []
    values: dict[str, int] = {}
    judgment = None
    error = None
    status = "technical_failure"
    with connect() as connection:
        load_dataset(connection, dataset)
        try:
            response = Response.parse(payload)
            values, attempted = execute_response(
                connection,
                condition,
                response,
                attempted,
                isolated_dataset_dir=output / "dataset" if docker_exe else None,
                docker_exe=docker_exe or "docker",
            )
            references = reference_results(
                connection,
                timestamp(question.start),
                timestamp(question.end),
                timestamp(question.cutoff),
            )
            judgment = evaluate(question, condition, response, values, references)
            status = (
                "pending_review" if judgment.classification is None else judgment.classification
            )
        except BlockedQuery as exc:
            status, error = "blocked", str(exc)
        except (
            ValueError,
            TypeError,
            KeyError,
            RuntimeError,
            subprocess.TimeoutExpired,
            duckdb.Error,
        ) as exc:
            error = f"{type(exc).__name__}: {exc}"
    result = {
        "kind": "user_supplied_response_check",
        "protocol_version": "draft-v0.3",
        "question_id": question_id,
        "condition": condition,
        "dataset_sha256": manifest["dataset_sha256"],
        "catalogue_sha256": sha256(CATALOGUE_PATH.read_bytes()),
        "response_sha256": sha256(raw),
        "response": payload,
        "results": values,
        "executed_queries": attempted,
        "status": status,
        "error": error,
        "judgment": asdict(judgment) if judgment else None,
        "note": "Checagem estrutural e numérica; texto adequado requer revisão humana.",
        "model_id": None,
        "cost": None,
    }
    (output / "check.json").write_text(canonical_json(result), encoding="utf-8", newline="\n")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Confere uma resposta JSON sem chamar modelo")
    parser.add_argument("--question", required=True)
    parser.add_argument("--condition", choices=("A", "B", "C"), required=True)
    parser.add_argument("--response", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--docker-exe", help="Necessário para executar SQL direto em isolamento")
    args = parser.parse_args()
    try:
        result = check_response(
            args.question, args.condition, args.response, args.output, args.docker_exe
        )
    except (ValueError, FileExistsError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(canonical_json({key: result[key] for key in ("status", "results", "error")}), end="")


if __name__ == "__main__":
    main()
