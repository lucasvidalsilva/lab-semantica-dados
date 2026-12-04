"""Snapshots lógicos canônicos: hashes não dependem dos bytes do DuckDB."""

import hashlib
import json
import platform
from datetime import UTC, datetime
from pathlib import Path

import duckdb

from lab_semantica.data import ANCHOR, GENERATOR_VERSION, Dataset
from lab_semantica.database import SCHEMA_PATH, TABLES, connect, load_dataset
from lab_semantica.reference import END, EXP001_METRICS, ORACLE_DIR, START, reference_results


def canonical_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def dataset_snapshot(dataset: Dataset) -> dict[str, list[dict[str, object]]]:
    snapshot = {}
    for table in TABLES:
        rows = []
        for row in sorted(getattr(dataset, table), key=lambda row: row[0]):
            record = dict(row._asdict())
            for key, value in record.items():
                if isinstance(value, datetime):
                    record[key] = value.astimezone(UTC).isoformat().replace("+00:00", "Z")
            rows.append(record)
        snapshot[table] = rows
    return snapshot


def write_artifacts(
    dataset: Dataset, output: Path, dataset_kind: str, seed: int | None, extra_orders: int
) -> dict[str, object]:
    """Recusa sobrescrita; cria banco, snapshot, referências e manifesto local."""
    output.mkdir(parents=True, exist_ok=False)
    snapshot = dataset_snapshot(dataset)
    snapshot_text = canonical_json(snapshot)
    with connect(str(output / "dataset.duckdb")) as connection:
        load_dataset(connection, dataset)
        results = {
            metric: value
            for metric, value in reference_results(connection).items()
            if metric in EXP001_METRICS
        }
    references = {
        "period": {"start": START.isoformat(), "end_exclusive": END.isoformat()},
        "cutoff_exclusive": END.isoformat(),
        "values": results,
        "units": {
            metric: "count" if metric.endswith("customers") else "BRL_cents"
            for metric in EXP001_METRICS
        },
    }
    reference_text = canonical_json(references)
    package_dir = Path(__file__).parent
    source_paths = sorted(package_dir.glob("*.py"))
    source_paths += [SCHEMA_PATH, *sorted(ORACLE_DIR.glob("*.sql"))]
    project_dir = package_dir.parent
    input_names = (
        "pyproject.toml",
        "uv.lock",
        ".python-version",
        "experiments/exp-001/question.json",
    )
    manifest = {
        "artifact_version": "1",
        "protocol_status": "draft_v0.1",
        "dataset_kind": dataset_kind,
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "extra_orders": extra_orders,
        "anchor_utc": ANCHOR.isoformat(),
        "python_version": platform.python_version(),
        "duckdb_version": duckdb.__version__,
        "dataset_sha256": sha256(snapshot_text.encode("utf-8")),
        "references_sha256": sha256(reference_text.encode("utf-8")),
        "row_counts": {table: len(rows) for table, rows in snapshot.items()},
        "source_sha256": {
            path.relative_to(package_dir).as_posix(): sha256(path.read_bytes())
            for path in source_paths
        },
        "input_sha256": {name: sha256((project_dir / name).read_bytes()) for name in input_names},
    }
    for name, content in (
        ("dataset.json", snapshot_text),
        ("references.json", reference_text),
        ("manifest.json", canonical_json(manifest)),
    ):
        (output / name).write_text(content, encoding="utf-8", newline="\n")
    return manifest
