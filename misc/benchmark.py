import time
from mitre_ai_mapper.loader import load_attack_data, parse_techniques

from mitre_ai_mapper.search import (
    search_techniques,
    search_techniques_cosine,
    search_techniques_bm25f,
    search_techniques_hybrid,
    search_techniques_ngrams,
    search_techniques_weighted_hybrid,
    search_techniques_weighted_hybrid_2,
    search_techniques_weighted_hybrid_indexed
)

from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    tokenize,
)

from mitre_ai_mapper.bm25_index import BM25FIndex
from mitre_ai_mapper.ngrams import generate_ngrams, calculate_ngram_similarity
from mitre_ai_mapper.embeddings import EmbeddingRetreiver
from mitre_ai_mapper.eval import evaluate_results
from mitre_ai_mapper.retrieval_queries import ALL_QUERIES

data = load_attack_data("../data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

bm25_index = BM25FIndex(techniques)

bge_retriever = EmbeddingRetreiver()
bge_retriever.index_techniques(techniques)

documents = [f"{technique.name} {technique.description}" for technique in techniques]

idf_scores = calculate_inverse_document_frequency(documents)

queries = ALL_QUERIES

start_time = time.perf_counter()
all_results = {}

for item in queries:
    query = item["query"]
    technique_id = item["expected"]
    category_type = item["category"]

    technique = next((t for t in techniques if t.id == technique_id), None)

    print(f"\nQuery: {query}")
    print(f"Category Type: {category_type}")

    if technique is None:
        print(f"{technique_id} not found in dataset")
        continue

    query_terms = set(tokenize(query))
    document_terms = set(tokenize(f"{technique.name} {technique.description}"))

    print(f"Technique: {technique.name}")
    print(f"Query terms: {query_terms}")
    print(f"Matching terms: {query_terms & document_terms}")
    print(f"Missing terms: {query_terms - document_terms}")

    score = calculate_relevance_score(
        f"{technique.name} {technique.description}", query, idf_scores
    )

    print(f"Expected technique score: {score:.6f}")

    weighted_hybrid_bge_results = search_techniques_weighted_hybrid_indexed(bm25_index, query, bge_retriever)

    all_results[query] = weighted_hybrid_bge_results
    
    print("\nBM25F + BGE Model Pipeline (Weighted RRF) — Top 5:")

    for rank, (technique, score) in enumerate(weighted_hybrid_bge_results[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | WRRF: {score:.6f}")

    weighted_bge_expected_rank = next(
        (
            rank
            for rank, (result, score) in enumerate(weighted_hybrid_bge_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {weighted_bge_expected_rank}")

for split_name in ("development", "validation", "test"):
    evaluation = evaluate_results(
        queries,
        all_results,
        split=split_name,
    )

    print(f"\n{split_name.upper()} RESULTS")
    print("Overall:", evaluation["overall"])
    print("By Category:", evaluation["by_category"])
    print("Macro Category:", evaluation["macro_category"])

end_time = time.perf_counter()

total_time = end_time - start_time

print(f"\nTotal Benchmark Runtime: {total_time:.2f} seconds")
print(f"Total Benchmark Runtime: {total_time / 60:.2f} minutes")