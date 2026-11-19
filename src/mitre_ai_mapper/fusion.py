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



