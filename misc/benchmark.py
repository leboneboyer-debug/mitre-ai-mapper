from mitre_ai_mapper.loader import load_attack_data, parse_techniques
from mitre_ai_mapper.search import (
    search_techniques,
    search_techniques_cosine,
    search_techniques_bm25f,
    search_techniques_hybrid,
    search_techniques_ngrams
)
from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    tokenize,
)

from mitre_ai_mapper.ngrams import generate_ngrams, calculate_ngram_similarity
from mitre_ai_mapper.eval import evaluate_retrieval

data = load_attack_data("../data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

documents = [f"{technique.name} {technique.description}" for technique in techniques]

idf_scores = calculate_inverse_document_frequency(documents)

expected = {
    # T1003 - Credential Dumping
    "extract passwords from memory": "T1003",
    "retrieve Windows credentials": "T1003",
    "dump authentication secrets": "T1003",

    # T1087 - Account Discovery
    "enumerate user accounts": "T1087",
    "identify accounts on a system": "T1087",
    "list domain users": "T1087",

    # T1057 - Process Discovery
    "enumerate running processes": "T1057",
    "identify active processes": "T1057",
    "list processes executing on a host": "T1057",

    # T1082 - System Information Discovery
    "determine operating system version": "T1082",
    "gather host system information": "T1082",
    "identify hardware configuration": "T1082",

    # T1083 - File and Directory Discovery
    "enumerate files and folders": "T1083",
    "search directories on a compromised host": "T1083",
    "locate files on the filesystem": "T1083",
}

for query, technique_id in expected.items():
    technique = next((t for t in techniques if t.id == technique_id), None)

    print(f"\nQuery: {query}")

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

    results = search_techniques(techniques, query)

    print("\nTop 5 results:")

    for result in results[:5]:
        score = calculate_relevance_score(
            f"{result.name} {result.description}", query, idf_scores
        )

        print(f"{result.id} | {result.name} | {score:.6f}")

    cosine_results = search_techniques_cosine(techniques, query)

    print("\nCosine Similarity — Top 5:")

    for rank, result in enumerate(cosine_results[:5], start=1):
        print(f"{rank}. {result.id} | {result.name}")

    expected_rank = next(
        (
            rank
            for rank, result in enumerate(cosine_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {expected_rank}")

    bm25f_results = search_techniques_bm25f(techniques, query)

    print("\nBM25F — Top 5:")

    for rank, result in enumerate(bm25f_results[:5], start=1):
        print(f"{rank}. {result.id} | {result.name}")

    print("\nN-gram Similarity — Top 5:")

    scored_techniques = []

    for technique in techniques:
        score = calculate_ngram_similarity(query, technique.name)

        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    for rank, (technique, score) in enumerate(scored_techniques[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | {score:.4f}")

    expected_rank = next(
        (
            rank
            for rank, (technique, score) in enumerate(scored_techniques, start=1)
            if technique.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {expected_rank}")

    hybrid_results = search_techniques_hybrid(techniques, query)

    print("\nBM25F + N-Gram Pipeline (RRF) — Top 5:")

    for rank, (technique, score) in enumerate(hybrid_results[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | RRF: {score:.6f}")

    expected_rank = next(
        (
            rank
            for rank, (result, score) in enumerate(hybrid_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {expected_rank}")

methods = {
    "TF-IDF": search_techniques,
    "Cosine": search_techniques_cosine,
    "BM25F": search_techniques_bm25f,
    "N-Gram": search_techniques_ngrams,
    "Hybrid": search_techniques_hybrid
}

for name, search_function in methods.items():
    metrics = evaluate_retrieval(
        techniques,
        expected,
        search_function
    )

    print(f"\n{name}: {metrics}")
    


