"""Exporta casos e referências sintéticas verificáveis para a página estática."""

import argparse
from pathlib import Path

from lab_semantica.artifacts import canonical_json, dataset_snapshot, sha256
from lab_semantica.catalogue import CATALOGUE_PATH, load_catalogue
from lab_semantica.conditions import DEFINITIONS
from lab_semantica.contracts import timestamp
from lab_semantica.data import generate_dataset
from lab_semantica.database import connect, load_dataset
from lab_semantica.reference import METRICS, ORACLE_DIR, reference_results


def build_site_data() -> dict[str, object]:
    dataset = generate_dataset(extra_orders=0)
    snapshot = canonical_json(dataset_snapshot(dataset))
    questions = [question for question in load_catalogue() if question.split == "evaluation"]
    with connect() as connection:
        load_dataset(connection, dataset)
        cases = []
        for question in questions:
            values = reference_results(
                connection,
                timestamp(question.start),
                timestamp(question.end),
                timestamp(question.cutoff),
            )
            cases.append(
                {
                    "id": question.id,
                    "family": question.family,
                    "answerability": question.answerability,
                    "question": question.question,
                    "context": question.context,
                    "official_rule": question.official_rule,
                    "start": question.start,
                    "end_exclusive": question.end,
                    "cutoff_exclusive": question.cutoff,
                    "interpretations": [
                        {"metric_id": metric_id, "value": values[metric_id]}
                        for metric_id in question.interpretations
                    ],
                    "missing_information": question.missing_information,
                }
            )
    return {
        "kind": "synthetic_reference_not_model_results",
        "protocol_version": "draft-v0.3",
        "catalogue_sha256": sha256(CATALOGUE_PATH.read_bytes()),
        "dataset_sha256": sha256(snapshot.encode("utf-8")),
        "dataset_profile": "fixture_plus_three_fixed_contrasts",
        "order_count": len(dataset.orders),
        "metrics": [
            {
                "id": metric,
                "definition": DEFINITIONS[metric],
                "unit": "count" if metric.endswith("customers") else "BRL_cents",
                "sql": (ORACLE_DIR / f"{metric}.sql").read_text(encoding="utf-8").strip(),
                "sql_sha256": sha256((ORACLE_DIR / f"{metric}.sql").read_bytes()),
            }
            for metric in METRICS
        ],
        "cases": cases,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Exporta referências sintéticas para o site")
    parser.add_argument("--output", type=Path, default=Path("site/data.json"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(canonical_json(build_site_data()), encoding="utf-8", newline="\n")
    print(args.output)


if __name__ == "__main__":
    main()
