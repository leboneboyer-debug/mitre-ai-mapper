import pytest


from types import SimpleNamespace

from mitre_ai_mapper.eval import evaluate_results


def make_technique(technique_id):
    return SimpleNamespace(id=technique_id)


def test_evaluate_results_calculates_overall_metrics():
    queries = [
        {
            "query": "query one",
            "expected": "T1003",
            "category": "paraphrased_behavior",
            "split": "development",
        },
        {
            "query": "query two",
            "expected": "T1087",
            "category": "technical_description",
            "split": "development",
        },
        {
            "query": "query three",
            "expected": "T1057",
            "category": "paraphrased_behavior",
            "split": "development",
        },
    ]

    results = {
        "query one": [make_technique("T1003")],
        "query two": [
            make_technique("T1082"),
            make_technique("T1087"),
        ],
        "query three": [
            make_technique("T1082"),
            make_technique("T1083"),
            make_technique("T1057"),
        ],
    }

    metrics = evaluate_results(queries, results)

    assert metrics["overall"]["top_1"] == 1 / 3
    assert metrics["overall"]["top_5"] == 1.0
    assert abs(metrics["overall"]["mrr"] - (1 + 0.5 + 1 / 3) / 3) < 1e-9
    assert metrics["overall"]["query_count"] == 3


def test_evaluate_results_groups_by_category():
    queries = [
        {
            "query": "query one",
            "expected": "T1003",
            "category": "paraphrased_behavior",
            "split": "development",
        },
        {
            "query": "query two",
            "expected": "T1087",
            "category": "technical_description",
            "split": "development",
        },
        {
            "query": "query three",
            "expected": "T1057",
            "category": "paraphrased_behavior",
            "split": "development",
        },
    ]

    results = {
        "query one": [make_technique("T1003")],
        "query two": [make_technique("T1087")],
        "query three": [make_technique("T1057")],
    }

    metrics = evaluate_results(queries, results)

    assert metrics["by_category"]["paraphrased_behavior"]["query_count"] == 2
    assert metrics["by_category"]["technical_description"]["query_count"] == 1
    assert metrics["by_category"]["paraphrased_behavior"]["top_1"] == 1.0


def test_evaluate_results_handles_missing_results():
    queries = [
        {
            "query": "missing query",
            "expected": "T1003",
            "category": "abstract_behavior",
            "split": "development",
        }
    ]

    metrics = evaluate_results(queries, {})

    assert metrics["overall"]["top_1"] == 0.0
    assert metrics["overall"]["top_5"] == 0.0
    assert metrics["overall"]["mrr"] == 0.0


def test_evaluate_results_filters_by_split():
    queries = [
        {
            "query": "development query",
            "expected": "T1003",
            "category": "paraphrased_behavior",
            "split": "development",
        },
        {
            "query": "validation query",
            "expected": "T1087",
            "category": "technical_description",
            "split": "validation",
        },
    ]

    results = {
        "development query": [make_technique("T1003")],
        "validation query": [make_technique("T1082")],
    }

    metrics = evaluate_results(queries, results, split="development")

    assert metrics["overall"]["query_count"] == 1
    assert metrics["overall"]["top_1"] == 1.0


def test_evaluate_results_accepts_scored_tuples():
    queries = [
        {
            "query": "tuple query",
            "expected": "T1003",
            "category": "technical_description",
            "split": "development",
        }
    ]

    results = {
        "tuple query": [
            (make_technique("T1087"), 0.9),
            (make_technique("T1003"), 0.8),
        ]
    }

    metrics = evaluate_results(queries, results)

    assert metrics["overall"]["top_1"] == 0.0
    assert metrics["overall"]["top_5"] == 1.0
    assert metrics["overall"]["mrr"] == 0.5
