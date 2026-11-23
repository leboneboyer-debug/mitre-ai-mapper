from mitre_ai_mapper.models import Technique


def evaluate_retrieval(
    techniques: list[Technique], 
    expected: dict[str, str], 
    search_function
) -> dict[str, float]:

    metrics = {"top_1": 0, "top_5": 0, "mrr": 0.0}

    for query, expected_id in expected.items():
        results = search_function(techniques, query)

        rank = None

        for rank_position, technique in enumerate(results, start=1):
            if isinstance(technique, tuple):
                technique = technique[0]

            if technique.id == expected_id:
                rank = rank_position
                break

        if rank == 1:
            metrics["top_1"] += 1

        if rank is not None and rank <= 5:
            metrics["top_5"] += 1

        rr = 1 / rank if rank is not None else 0
        metrics["mrr"] += rr

    num_queries = len(expected)

    if num_queries == 0:
        return metrics

    for metric in metrics:
        metrics[metric] /= num_queries

    return metrics
