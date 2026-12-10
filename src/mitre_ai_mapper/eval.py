
from collections import defaultdict
from typing import Any

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.helpers import _unwrap_result

# Find the 1-based rank of the expected technique.
def _find_expected_rank(results, expected_id: str) -> int | None:
    for rank, item in enumerate(results, start=1):
        technique = item[0] if isinstance(item, tuple) else item

        if technique.id == expected_id:
            return rank

    return None

# Calculate Top-1, Top-5, and MRR from expected technique ranks.
def _calculate_metrics(ranks: list[int | None]) -> dict[str, float]:
    total = len(ranks)

    if total == 0:
        return {"top_1": 0.0, "top_5": 0.0, "mrr": 0.0}

    top_1 = sum(rank == 1 for rank in ranks)
    top_5 = sum(rank is not None and rank <= 5 for rank in ranks)
    mrr = sum(1 / rank if rank is not None else 0 for rank in ranks)

    return {
        "top_1": top_1 / total,
        "top_5": top_5 / total,
        "mrr": mrr / total,
    }


# Evaluates cached retrieval results.
def evaluate_results(
    queries: list[dict[str, str]],
    all_results: dict[str, list[Any]],
    split: str | None = None,
) -> dict[str, Any]:
    """
    Returns overall metrics, category metrics, macro-averaged category
    metrics, and a per-query diagnostic report.
    """
    selected_queries = [
        item for item in queries
        if split is None or item.get("split") == split
    ]

    overall_ranks = []
    category_ranks = defaultdict(list)

    for item in selected_queries:
        query = item["query"]
        expected_id = item["expected"]
        category = item.get("category", "uncategorized")

        results = all_results.get(query, [])
        rank = _find_expected_rank(results, expected_id)

        overall_ranks.append(rank)
        category_ranks[category].append(rank)

    overall = _calculate_metrics(overall_ranks)

    by_category = {
        category: {
            **_calculate_metrics(ranks),
            "query_count": len(ranks),
        }
        for category, ranks in sorted(category_ranks.items())
    }

    category_count = len(by_category)

    if category_count:
        macro_category = {
            metric: sum(
                category_metrics[metric]
                for category_metrics in by_category.values()
            ) / category_count
            for metric in ("top_1", "top_5", "mrr")
        }
    else:
        macro_category = {
            "top_1": 0.0,
            "top_5": 0.0,
            "mrr": 0.0,
        }

    return {
        "overall": {
            **overall,
            "query_count": len(selected_queries),
        },
        "by_category": by_category,
        "macro_category": macro_category,
    }


# Compatibility wrapper for evaluating live retrieval functions.
def evaluate_retrieval(
    techniques: list[Technique],
    expected: dict[str, str],
    search_function,
) -> dict[str, float]:
    all_results = {}

    for query in expected:
        all_results[query] = search_function(techniques, query)

    queries = [
        {
            "query": query,
            "expected": expected_id,
            "category": "uncategorized",
            "split": "development",
        }
        for query, expected_id in expected.items()
    ]

    return {
    key: value
    for key, value in evaluate_results(
        queries, all_results
    )["overall"].items()
    if key in ("top_1", "top_5", "mrr")
}


def compare_top1_predictions(
    expected_technique_id: str,
    wrrf_results: list,
    conditional_results: list
) -> dict:
    wrrf_top1_id = (
        wrrf_results[0][0].id if wrrf_results else None
    )

    conditional_top1_id = (
        conditional_results[0][0].id if conditional_results else None
    )

    wrrf_correct = wrrf_top1_id == expected_technique_id
    conditional_correct = conditional_top1_id == expected_technique_id

    if not wrrf_results or not conditional_results:
        outcome = "no_prediction"
    elif not wrrf_correct and conditional_correct:
        outcome = "correction"
    elif wrrf_correct and not conditional_correct:
        outcome = "regression"
    elif wrrf_correct and conditional_correct:
        outcome = "unchanged_correct"
    else:
        outcome = "unchanged_error"

    return {
        "expected_id": expected_technique_id,
        "wrrf_top1_id": wrrf_top1_id,
        "conditional_top1_id": conditional_top1_id,
        "wrrf_correct": wrrf_correct,
        "conditional_correct": conditional_correct,
        "outcome": outcome
    }



