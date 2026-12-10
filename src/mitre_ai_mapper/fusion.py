from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.reranker import TechniqueReranker


# Combines multiple ranked lists into a single ranked list using Reciprocal Rank Fusion.
def reciprocal_rank_fusion(
    ranked_lists: list[list[Technique]],
    k: int = 60
) -> list[tuple[Technique, float]]:

    scores = {}
    techniques_by_id = {}

    for ranked_list in ranked_lists:
        seen = set()
        deduplicated_list = []

        # Deduplication removes later duplicate occurrences in the list so later items shift up and take the removed duplicates' rank positions.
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


# Combines multiple ranked lists using weighted Reciprocal Rank Fusion.
def weighted_reciprocal_rank_fusion(
    ranked_lists: list[list[Technique] | list[tuple[Technique, float]]],
    weights: list[float],
    k: int = 15,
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

        # Deduplication removes later duplicate occurrences in the list 
        # so later items shift up and take the removed duplicates' rank positions.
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

def conditional_rerank(
    query: str,
    wrrf_results: list,
    reranker: TechniqueReranker,
    top_n: int = 20,
    category: str | None = None
) -> tuple[list, bool]:

        if not wrrf_results:
            return [], False

        # Run the cross-encoder against the WRRF candidates.
        ce_results = reranker.rerank(
            query=query,
            candidates=wrrf_results[:top_n],
            top_n=top_n,
            category=category
        )

        if not ce_results:
            return wrrf_results, False

        wrrf_top_id = wrrf_results[0][0].id
        ce_top_id = ce_results[0]["technique"].id

        # Agreement: preserve the original WRRF ranking.
        if wrrf_top_id == ce_top_id:
            return wrrf_results, False

        # Disagreement: use the cross-encoder ranking.
        conditional_results = [
            (result["technique"], result["rerank_score"])
            for result in ce_results
        ]

        return conditional_results, True
