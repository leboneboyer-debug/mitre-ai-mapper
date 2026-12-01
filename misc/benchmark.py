import time
from mitre_ai_mapper.loader import load_attack_data, parse_techniques

from mitre_ai_mapper.search import (
    search_techniques,
    search_techniques_cosine,
    search_techniques_bm25f,
    search_techniques_hybrid,
    search_techniques_ngrams,
    search_techniques_weighted_hybrid,
    search_techniques_weighted_hybrid_2
)

from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    tokenize,
)

from mitre_ai_mapper.ngrams import generate_ngrams, calculate_ngram_similarity

from mitre_ai_mapper.embeddings import EmbeddingRetreiver

from mitre_ai_mapper.eval import evaluate_retrieval


data = load_attack_data("../data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)


bge_retriever = EmbeddingRetreiver()
bge_retriever.index_techniques(techniques)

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
    # T1110 - Brute Force
    "guess account passwords": "T1110",
    "attempt repeated password logins": "T1110",
    "try different password combinations against an account": "T1110",
    # T1059 - Command and Scripting Interpreter
    "execute commands through a shell": "T1059",
    "run commands using PowerShell": "T1059",
    "use a command interpreter to execute commands": "T1059",
    # T1041 - Exfiltration Over C2 Channel
    "send collected data over command and control": "T1041",
    "transfer stolen files through a C2 channel": "T1041",
    "exfiltrate data using an established command and control connection": "T1041",
    # T1046 - Network Service Discovery
    "scan hosts for open network services": "T1046",
    "identify listening services on remote systems": "T1046",
    "probe a network to find running services": "T1046",
    # T1021 - Remote Services
    "access systems through remote services": "T1021",
    "use SSH as a remote service to access another system": "T1021",
    # T1076 - Remote Desktop Protocol
    "use RDP to connect to another computer": "T1076",
}

start_time = time.perf_counter()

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

    bm25f_results = search_techniques_bm25f(techniques, query)

    print("\nBM25F — Top 5:")

    for rank, result in enumerate(bm25f_results[:5], start=1):
        print(f"{rank}. {result.id} | {result.name}")

    bm25f_rank = next(
        (
            rank
            for rank, result in enumerate(bm25f_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {bm25f_rank}")

    print("\nN-gram Similarity — Top 5:")

    scored_techniques = []

    for technique in techniques:
        score = calculate_ngram_similarity(query, technique.name)

        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    for rank, (technique, score) in enumerate(scored_techniques[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | {score:.4f}")

    ngram_rank = next(
        (
            rank
            for rank, (technique, score) in enumerate(scored_techniques, start=1)
            if technique.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {ngram_rank}")

    hybrid_results = search_techniques_hybrid(techniques, query)

    print("\nBM25F + N-Gram Pipeline (RRF) — Top 5:")

    for rank, (technique, score) in enumerate(hybrid_results[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | RRF: {score:.6f}")

    hybrid_rank = next(
        (
            rank
            for rank, (result, score) in enumerate(hybrid_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {hybrid_rank}")

    weighted_hybrid_results = search_techniques_weighted_hybrid(techniques, query)

    print("\nBM25F + N-Gram Pipeline (Weighted RRF) — Top 5:")

    for rank, (technique, score) in enumerate(weighted_hybrid_results[:5], start=1):
        print(f"{rank}. {technique.id} | {technique.name} | RRF: {score:.6f}")

    weighted_expected_rank = next(
        (
            rank
            for rank, (result, score) in enumerate(weighted_hybrid_results, start=1)
            if result.id == technique_id
        ),
        None,
    )

    print(f"Expected technique rank: {weighted_expected_rank}")

    weighted_hybrid_bge_results = search_techniques_weighted_hybrid_2(techniques, query, bge_retriever)

    print("BM25F + BGE Model Pipeline (Weighted RRF) — Top 5:")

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


methods = {
    "BM25F": search_techniques_bm25f,
    "N-Gram": search_techniques_ngrams,
    "BM25F + N-Grams Hybrid Retrieval": search_techniques_hybrid,
    "Weighted BM25 + N-Grams Hybrid Retrieval": search_techniques_weighted_hybrid,
    "Weighted BM25 + BGE Model Hybrid Retrieval": search_techniques_weighted_hybrid_2
}

for name, search_function in methods.items():
    metrics = evaluate_retrieval(techniques, expected, search_function)

    print(f"\n{name}: {metrics}")

end_time = time.perf_counter()

total_time = end_time - start_time

print(f"\nTotal Benchmark Runtime: {total_time:.2f} seconds")
print(f"Total Benchmark Runtime: {total_time / 60:.2f} minutes")