import json
import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest

from lab_semantica.artifacts import canonical_json, dataset_snapshot, sha256, write_artifacts
from lab_semantica.data import generate_dataset, minimal_fixture
from lab_semantica.database import connect, load_dataset, validate_integrity
from lab_semantica.reference import reference_results


@pytest.mark.parametrize("seed", [0, 1, 202611, -7])
def test_generator_repeatability_integrity_and_seed(seed):
    dataset = generate_dataset(seed, extra_orders=20)
    assert dataset == generate_dataset(seed, extra_orders=20)
    assert dataset != generate_dataset(seed + 1, extra_orders=20)
    assert len(dataset.orders) == 27
    with connect() as database:
        load_dataset(database, dataset)
        validate_integrity(database)
        results = reference_results(database)
        assert results["enabled_customers"] == 2
        assert results["purchasing_customers"] <= 3
        assert results["net_completed_sales_value"] <= results["completed_sales_value"]
        assert database.execute("""
            SELECT COUNT(*) FROM orders WHERE customer_id = 'C02'
        """).fetchone() == (0,)


def test_fixed_temporal_contrasts_have_independent_manual_expectations():
    with connect() as database:
        load_dataset(database, generate_dataset(extra_orders=0))
        assert reference_results(database) == {
            "registered_order_value": 276000,
            "completed_sales_value": 194000,
            "completed_order_value_by_order_date": 189000,
            "net_completed_sales_value": 174000,
            "cash_received": 182000,
            "enabled_customers": 2,
            "purchasing_customers": 3,
        }


def test_negative_size_is_rejected():
    with pytest.raises(ValueError):
        generate_dataset(extra_orders=-1)


def test_snapshot_is_independent_of_row_order():
    dataset = minimal_fixture()
    reordered = replace(
        dataset,
        orders=tuple(reversed(dataset.orders)),
        order_items=tuple(reversed(dataset.order_items)),
    )
    assert dataset_snapshot(dataset) == dataset_snapshot(reordered)


def test_artifacts_hashes_persistence_and_refusal_to_overwrite(tmp_path):
    dataset = minimal_fixture()
    first, second = tmp_path / "first", tmp_path / "second"
    manifest = write_artifacts(dataset, first, "fixture", None, 0)
    assert manifest == write_artifacts(dataset, second, "fixture", None, 0)
    for filename in ("dataset.json", "references.json", "manifest.json"):
        assert (first / filename).read_bytes() == (second / filename).read_bytes()
    assert manifest["dataset_sha256"] == sha256((first / "dataset.json").read_bytes())
    assert manifest["references_sha256"] == sha256((first / "references.json").read_bytes())
    with connect(str(first / "dataset.duckdb")) as database:
        assert reference_results(database)["net_completed_sales_value"] == 160000
    with pytest.raises(FileExistsError):
        write_artifacts(dataset, first, "fixture", None, 0)


def test_cli_reproduces_across_processes(tmp_path):
    # uv offline será validado também na linha de comando; subprocessos usam o Python já instalado.
    env = {**os.environ, "UV_OFFLINE": "1", "PYTHONHASHSEED": "13"}
    outputs = (tmp_path / "a", tmp_path / "b")
    for output in outputs:
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "lab_semantica",
                "--dataset",
                "generated",
                "--seed",
                "42",
                "--extra-orders",
                "5",
                "--output",
                str(output),
            ],
            env=env,
            capture_output=True,
            text=True,
            check=True,
        )
        assert json.loads(result.stdout)["seed"] == 42
        env["PYTHONHASHSEED"] = "99"
    for filename in ("dataset.json", "references.json", "manifest.json"):
        assert (outputs[0] / filename).read_bytes() == (outputs[1] / filename).read_bytes()


def test_checked_in_fixture_fingerprint():
    expected = json.loads(
        Path("experiments/exp-001/fixture-reference.json").read_text(encoding="utf-8")
    )
    assert expected["dataset_sha256"] == sha256(
        canonical_json(dataset_snapshot(minimal_fixture())).encode("utf-8")
    )


def test_checked_in_generated_fingerprint_and_results():
    expected = json.loads(
        Path("experiments/exp-001/generated-reference.json").read_text(encoding="utf-8")
    )
    dataset = generate_dataset()
    assert expected["dataset_sha256"] == sha256(
        canonical_json(dataset_snapshot(dataset)).encode("utf-8")
    )
    with connect() as database:
        load_dataset(database, dataset)
        actual = reference_results(database)
        assert {metric: actual[metric] for metric in expected["values"]} == expected["values"]
