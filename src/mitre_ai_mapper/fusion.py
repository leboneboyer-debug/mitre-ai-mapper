from mitre_ai_mapper.models import Technique


def reciprocal_rank_fusion(
    ranked_lists: list[list[Technique]],
    k: int = 60
) -> list[tuple[Technique, float]]:

    scores = {}
    techniques_by_id = {}

    for ranked_list in ranked_lists:
        seen = set()
        deduplicated_list = []

        for technique in ranked_list:
            if technique.id not in seen:
                seen.add(technique.id)
                deduplicated_list.append(technique)

        for rank, technique in enumerate(deduplicated_list, start=1):
            contribution = 1 / (k + rank)

            scores[technique.id] = scores.get(technique.id, 0.0) + contribution

            techniques_by_id[technique.id] = technique

    sorted_items = sorted(
        scores.items(), 
        key=lambda item: item[1], 
        reverse=True
    )

    return [(techniques_by_id[tech_id], score) for tech_id, score in sorted_items]


def weighted_reciprocal_rank_fusion(
    ranked_lists: list[list[Technique] | list[tuple[Technique, float]]],
    weights: list[float],
    k: int = 60,
) -> list[tuple[Technique, float]]:

    if len(weights) != len(ranked_lists):
        raise ValueError("Each ranked list must have a corresponding weight")

    if any(weight < 0 for weight in weights):
        raise ValueError("Weights cannot be negative")

    if not any(weight > 0 for weight in weights):
        raise ValueError("At least one weight must be positive")

    scores = {}
    techniques_by_id = {}

    for ranked_list, weight in zip(ranked_lists, weights):
        seen = set()
        deduplicated_list = []

        for item in ranked_list:
            technique = item[0] if isinstance(item, tuple) else item

            if technique.id not in seen:
                seen.add(technique.id)
                deduplicated_list.append(technique)

        for rank, technique in enumerate(deduplicated_list, start=1):
            contribution = weight / (k + rank)

            scores[technique.id] = scores.get(technique.id, 0.0) + contribution

            techniques_by_id[technique.id] = technique

    sorted_items = sorted(
        scores.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    return [(techniques_by_id[tech_id], score) for tech_id, score in sorted_items]
