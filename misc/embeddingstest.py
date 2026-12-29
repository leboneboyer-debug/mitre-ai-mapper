from mitre_ai_mapper.embeddings import EmbeddingRetreiver
from mitre_ai_mapper.loader import (
    load_attack_data,
    parse_techniques
)

data = load_attack_data("../data/raw/enterprise-attack-20.2.json")
techniques = parse_techniques(data)

retriever = EmbeddingRetreiver()

retriever.index_techniques(techniques)

query = "dump credentials from a compromised machine"

results = retriever.search(query, top_k=5)

print("\nBGE Embedding Results — Top 5:")

for rank, (technique, score) in enumerate(results, start=1):
    print(
        f"{rank}. {technique.id} | "
        f"{technique.name} | "
        f"Similarity: {score:.4f}"
    )
