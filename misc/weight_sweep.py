from mitre_ai_mapper.loader import load_attack_data, parse_techniques
from mitre_ai_mapper.bm25_index import BM25FIndex
from mitre_ai_mapper.embeddings import EmbeddingRetreiver
from mitre_ai_mapper.fusion import weighted_reciprocal_rank_fusion
from mitre_ai_mapper.queries.retrieval_queries import ALL_QUERIES

techniques = parse_techniques(load_attack_data("../data/raw/enterprise-attack-20.2.json"))
index = BM25FIndex(techniques, fields=("name", "description", "tactics", "data_sources", "procedures"))
retriever = EmbeddingRetreiver()
retriever.index_techniques(techniques)

queries = [q for q in ALL_QUERIES if q["split"] in ("development", "validation")]
keyword = {q["query"]: index.search(q["query"]) for q in queries}
dense = {q["query"]: retriever.search(q["query"], top_k=50) for q in queries}

for depth in (10, 50):
    for bm25_weight in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
        line = f"depth={depth:2} bm25={bm25_weight:.1f}"
        for split in ("development", "validation"):
            items = [q for q in queries if q["split"] == split]
            top1 = top10 = 0
            for q in items:
                fused = weighted_reciprocal_rank_fusion(
                    [keyword[q["query"]], dense[q["query"]][:depth]],
                    weights=[bm25_weight, 1 - bm25_weight])
                ids = [t.id for t, _ in fused[:10]]
                top1 += ids[:1] == [q["expected"]]
                top10 += q["expected"] in ids
            line += f" | {split[:3]} top1={top1:2} top10={top10:2} of {len(items)}"
        print(line)