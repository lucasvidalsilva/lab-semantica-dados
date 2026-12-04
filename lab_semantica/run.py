"""Ensaio de engenharia offline com respostas fixas, nunca um benchmark de LLM."""

import argparse
import json
import platform
from collections import Counter
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path
from random import Random
from time import perf_counter

import duckdb

from lab_semantica.artifacts import canonical_json, dataset_snapshot, sha256
from lab_semantica.catalogue import CATALOGUE_PATH, load_catalogue
from lab_semantica.compiler import compile_request, execute_request
from lab_semantica.conditions import build_context
from lab_semantica.contracts import Response, timestamp
from lab_semantica.data import DEFAULT_SEED, generate_dataset
from lab_semantica.database import connect, load_dataset
from lab_semantica.evaluation import Judgment, evaluate
from lab_semantica.isolated import run_sql
from lab_semantica.reference import reference_results

SCRIPT_PATH = CATALOGUE_PATH.with_name("scripted-responses.json")


class BlockedQuery(ValueError):
    """SQL livre permanece bloqueado enquanto não houver executor isolado validado."""


def execute_response(
    connection: duckdb.DuckDBPyConnection | None,
    condition: str,
    response: Response,
    audit_queries: list[dict[str, object]] | None = None,
    isolated_dataset_dir: Path | None = None,
    docker_exe: str = "docker",
) -> tuple[dict[str, int], list[dict[str, object]]]:
    if condition not in {"A", "B", "C"}:
        raise ValueError("Unknown condition")
    if response.sql is not None:
        if isolated_dataset_dir is None:
            raise BlockedQuery("Arbitrary SQL disabled: isolated executor not available")
        queries = [] if audit_queries is None else audit_queries
        queries.append(
            {
                "sql": response.sql,
                "parameters": {},
                "status": "attempted",
                "executor": "docker_isolated",
            }
        )
        output = run_sql(response.sql, isolated_dataset_dir, docker_exe)
        if output["columns"] != list(response.interpretation_ids) or len(output["rows"]) != 1:
            raise ValueError("SQL result must have one row and columns named by interpretation IDs")
        values = output["rows"][0]
        if any(type(value) is not int for value in values):
            raise ValueError("SQL result values must be integers")
        queries[-1]["status"] = "success"
        return dict(zip(response.interpretation_ids, values, strict=True)), queries
    if response.metric_requests and condition != "C":
        raise BlockedQuery("A/B require SQL; controlled metric requests are exclusive to C")
    if response.metric_requests and connection is None:
        raise ValueError("Controlled metric requests require a database connection")
    values = {}
    queries = [] if audit_queries is None else audit_queries
    for request in response.metric_requests:
        query = compile_request(request)
        queries.append(
            {
                "sql": query.sql,
                "parameters": {key: value.isoformat() for key, value in query.parameters.items()},
                "status": "attempted",
            }
        )
        values[request.metric_id] = execute_request(connection, request)
        queries[-1]["status"] = "success"
    return values, queries


def run_simulation(
    output: Path, seed: int = DEFAULT_SEED, repetitions: int = 1
) -> dict[str, object]:
    if not 1 <= repetitions <= 3:
        raise ValueError("Require 1..3 engineering repetitions")
    questions = [item for item in load_catalogue() if item.split == "pilot"]
    scripts = json.loads(SCRIPT_PATH.read_text(encoding="utf-8"))
    if scripts.get("simulation") is not True:
        raise ValueError("Scripted adapter must identify itself as simulation")
    output.mkdir(parents=True, exist_ok=False)
    dataset = generate_dataset()
    snapshot_text = canonical_json(dataset_snapshot(dataset))
    dataset_hash = sha256(snapshot_text.encode("utf-8"))
    (output / "dataset.json").write_text(snapshot_text, encoding="utf-8", newline="\n")
    rng = Random(seed)
    schedule = []
    for question in questions:
        for repetition in range(1, repetitions + 1):
            conditions = ["A", "B", "C"]
            rng.shuffle(conditions)
            schedule.extend((question, condition, repetition) for condition in conditions)
    statuses: Counter[str] = Counter()
    started = 0
    with (
        connect() as connection,
        (output / "events.jsonl").open("x", encoding="utf-8", newline="\n") as events,
    ):
        load_dataset(connection, dataset)
        for question, condition, repetition in schedule:
            started += 1
            context = build_context(question, condition)
            context_text = canonical_json(context)
            begin, began = perf_counter(), datetime.now(UTC).isoformat()
            response_payload, results, queries, error = None, {}, [], None
            judgment = Judgment("technical_failure", "technical_failure", False, "not_started")
            try:
                # Adapter sem histórico: lê somente ID/condição de um roteiro fixo explícito.
                response_payload = scripts["responses"][question.id][condition]
                response = Response.parse(response_payload)
                results, queries = execute_response(connection, condition, response, queries)
                references = reference_results(
                    connection,
                    timestamp(question.start),
                    timestamp(question.end),
                    timestamp(question.cutoff),
                )
                judgment = evaluate(question, condition, response, results, references)
                status = (
                    "pending_review" if judgment.classification is None else judgment.classification
                )
            except BlockedQuery as exc:
                status, error = "blocked", str(exc)
                judgment = Judgment("blocked", "blocked", False, error)
            except (ValueError, KeyError, TypeError, duckdb.Error) as exc:
                status, error = "technical_failure", f"{type(exc).__name__}: {exc}"
                judgment = Judgment(status, status, False, error)
            statuses[status] += 1
            event = {
                "run_id": output.name,
                "question_id": question.id,
                "condition_id": condition,
                "repetition": repetition,
                "model_id": "scripted-fixture-v1",
                "provider": "none",
                "simulation": True,
                "protocol_version": "draft-v0.3",
                "dataset_sha256": dataset_hash,
                "prompt_sha256": sha256(context_text.encode("utf-8")),
                "context": context,
                "started_at": began,
                "finished_at": datetime.now(UTC).isoformat(),
                "elapsed_ms": round((perf_counter() - begin) * 1000, 3),
                "response": response_payload,
                "results": results,
                "executed_queries": queries,
                "status": status,
                "error": error,
                "judgment": asdict(judgment),
                "tokens": None,
                "cost": None,
                "commit": None,
                "attempt": 1,
                "retry_policy": "none",
            }
            events.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
            events.flush()
    summary = {
        "simulation": True,
        "kind": "engineering_rehearsal",
        "warning": "Respostas fixas de teste. Não mede desempenho de modelos nem compara A/B/C.",
        "planned": len(schedule),
        "started": started,
        "not_started": len(schedule) - started,
        "status_counts": dict(sorted(statuses.items())),
        "llm_metrics": None,
        "seed": seed,
        "repetitions": repetitions,
    }
    project_dir = Path(__file__).parent.parent
    source_paths = [
        *sorted((project_dir / "lab_semantica").glob("*.py")),
        *sorted((project_dir / "lab_semantica").glob("*.sql")),
        *sorted((project_dir / "lab_semantica/oracle").glob("*.sql")),
        project_dir / "uv.lock",
        project_dir / "pyproject.toml",
        project_dir / ".python-version",
        project_dir / "docs/02-metodologia.md",
        project_dir / "docs/04-avaliacao.md",
    ]
    manifest = {
        **summary,
        "protocol_version": "draft-v0.3",
        "dataset_sha256": dataset_hash,
        "catalogue_sha256": sha256(CATALOGUE_PATH.read_bytes()),
        "scripted_responses_sha256": sha256(SCRIPT_PATH.read_bytes()),
        "events_sha256": sha256((output / "events.jsonl").read_bytes()),
        "python_version": platform.python_version(),
        "duckdb_version": duckdb.__version__,
        "source_sha256": {
            path.relative_to(project_dir).as_posix(): sha256(path.read_bytes())
            for path in source_paths
        },
    }
    for name, value in (("summary.json", summary), ("manifest.json", manifest)):
        (output / name).write_text(canonical_json(value), encoding="utf-8", newline="\n")
    (output / "report.md").write_text(
        "# Ensaio offline de engenharia\n\n"
        + summary["warning"]
        + "\n\n"
        + f"Planejadas: {len(schedule)}; iniciadas: {started}.\n\n"
        + "\n".join(f"- {name}: {count}" for name, count in sorted(statuses.items()))
        + "\n\nSQL livre bloqueado. Julgamentos linguísticos aguardam revisão humana.\n",
        encoding="utf-8",
        newline="\n",
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ensaio offline, com respostas fixas identificadas"
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    parser.add_argument("--repetitions", type=int, choices=(1, 2, 3), default=1)
    args = parser.parse_args()
    try:
        summary = run_simulation(args.output, args.seed, args.repetitions)
    except FileExistsError:
        parser.error("Diretório de saída já existe; escolha outro")
    print(canonical_json(summary), end="")


if __name__ == "__main__":
    main()
