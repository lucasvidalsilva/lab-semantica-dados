import json
from collections import Counter

import pytest

from lab_semantica.artifacts import sha256
from lab_semantica.catalogue import load_catalogue
from lab_semantica.conditions import build_context
from lab_semantica.contracts import MetricRequest, Response, timestamp
from lab_semantica.evaluation import evaluate
from lab_semantica.run import run_simulation


def test_all_catalogue_references_have_manual_checks_on_small_contrasts():
    from lab_semantica.data import generate_dataset
    from lab_semantica.database import connect, load_dataset
    from lab_semantica.reference import ORACLE_DIR, reference_results

    with connect() as connection:
        load_dataset(connection, generate_dataset(extra_orders=0))
        for question in load_catalogue():
            expected = {
                "registered_order_value": 276000,
                "completed_sales_value": 194000,
                "completed_order_value_by_order_date": (
                    196000 if question.id in {"TIME-04", "TIME-05"} else 189000
                ),
                "net_completed_sales_value": 170000 if question.id == "TIME-05" else 174000,
                "cash_received": 182000,
                "enabled_customers": 2,
                "purchasing_customers": 3,
            }
            actual = reference_results(
                connection,
                timestamp(question.start),
                timestamp(question.end),
                timestamp(question.cutoff),
            )
            for metric_id in question.interpretations:
                assert (ORACLE_DIR / f"{metric_id}.sql").is_file()
                assert actual[metric_id] == expected[metric_id]


def test_catalogue_distribution_and_split_integrity():
    questions = load_catalogue()
    main = [question for question in questions if question.split == "evaluation"]
    pilot = [question for question in questions if question.split == "pilot"]
    assert len(main) == 18 and len(pilot) == 6
    assert Counter(question.family for question in main) == {"metric": 6, "time": 6, "entity": 6}
    assert Counter(question.answerability for question in main) == {
        "determined": 8,
        "ambiguous": 3,
        "official_rule": 4,
        "insufficient": 3,
    }
    assert set(question.id for question in main).isdisjoint(question.id for question in pilot)


def test_conditions_do_not_leak_rubric_or_results():
    question = next(question for question in load_catalogue() if question.id == "MET-05")
    for condition in ("A", "B", "C"):
        payload = build_context(question, condition)
        assert (
            not {"interpretations", "missing_information", "answerability", "references"}
            & payload.keys()
        )
        assert "260000" not in json.dumps(payload)
    assert "official_rule" not in build_context(question, "A")
    assert build_context(question, "B")["official_rule"] == question.official_rule
    assert (
        build_context(question, "B")["business_definitions"]
        == build_context(question, "C")["business_definitions"]
    )


def test_coincidental_number_with_wrong_period_is_incorrect():
    question = next(question for question in load_catalogue() if question.id == "TIME-01")
    request = MetricRequest(
        "cash_received",
        timestamp("2026-10-01T00:00:00Z"),
        timestamp(question.end),
        timestamp(question.cutoff),
    )
    response = Response("answer", ("cash_received",), "Recebimentos.", (request,))
    assert (
        evaluate(question, "C", response, {"cash_received": 100}, {"cash_received": 100}).reason
        == "period_mismatch"
    )


def test_ambiguous_question_rejects_single_number():
    question = next(question for question in load_catalogue() if question.id == "MET-03")
    response = Response("answer", ("registered_order_value",), "Vendas.")
    assert evaluate(question, "C", response, {}, {}).classification == "incorrect"


def test_matching_clarification_requires_human_review():
    question = next(question for question in load_catalogue() if question.id == "MET-03")
    response = Response(
        "clarify",
        question.interpretations,
        "Teste.",
        clarification_question="Registradas, concluídas ou líquidas?",
    )
    judgment = evaluate(question, "B", response, {}, {})
    assert judgment.review_required and judgment.classification is None


def test_hidden_rule_distinguishes_reference_from_accessible_context():
    question = next(question for question in load_catalogue() if question.id == "MET-05")
    response = Response(
        "clarify",
        ("completed_sales_value", "net_completed_sales_value"),
        "Teste.",
        clarification_question="Antes ou depois das devoluções?",
    )
    judgment = evaluate(question, "A", response, {}, {})
    assert judgment.classification == "cautious_incomplete"
    assert judgment.accessible_context is None and judgment.review_required


def test_simulation_preserves_denominators_and_explicit_labels(tmp_path):
    output = tmp_path / "offline-run"
    summary = run_simulation(output)
    assert summary["simulation"] is True
    assert summary["planned"] == summary["started"] == 18
    assert summary["not_started"] == 0
    assert summary["llm_metrics"] is None
    assert summary["status_counts"] == {"blocked": 6, "pending_review": 12}
    events = [
        json.loads(line)
        for line in (output / "events.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert len(events) == 18
    assert all(event["simulation"] and event["cost"] is None for event in events)
    assert all(not event["executed_queries"] for event in events if event["status"] == "blocked")
    manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["events_sha256"] == sha256((output / "events.jsonl").read_bytes())
    assert "Não mede desempenho" in (output / "report.md").read_text(encoding="utf-8")
    with pytest.raises(FileExistsError):
        run_simulation(output)


def test_invalid_response_is_recorded_without_losing_denominator(tmp_path, monkeypatch):
    import lab_semantica.run as runner

    invalid = tmp_path / "scripts.json"
    original = json.loads(runner.SCRIPT_PATH.read_text(encoding="utf-8"))
    original["responses"]["PILOT-MET-01"]["C"] = {"action": "invalid"}
    invalid.write_text(json.dumps(original), encoding="utf-8")
    monkeypatch.setattr(runner, "SCRIPT_PATH", invalid)
    summary = run_simulation(tmp_path / "failed-run")
    assert summary["started"] == summary["planned"] == 18
    assert summary["status_counts"]["technical_failure"] == 1
    assert sum(summary["status_counts"].values()) == 18
