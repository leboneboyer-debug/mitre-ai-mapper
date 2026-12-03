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

data = load_attack_data("../data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

bm25_index = BM25FIndex(techniques)

bge_retriever = EmbeddingRetreiver()
bge_retriever.index_techniques(techniques)

documents = [f"{technique.name} {technique.description}" for technique in techniques]

idf_scores = calculate_inverse_document_frequency(documents)

queries = [
    # T1003 - Credential Dumping
    {"query": "extract passwords from memory", "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},
    {"query": "retrieve Windows credentials", "expected": "T1003", "category": "technical_description", "split": "development"},
    {"query": "dump authentication secrets", "expected": "T1003", "category": "paraphrased_behavior", "split": "development"},

    # T1087 - Account Discovery
    {"query": "enumerate user accounts", "expected": "T1087", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify accounts on a system", "expected": "T1087", "category": "abstract_behavior", "split": "development"},
    {"query": "list domain users", "expected": "T1087", "category": "technical_description", "split": "development"},

    # T1057 - Process Discovery
    {"query": "enumerate running processes", "expected": "T1057", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify active processes", "expected": "T1057", "category": "abstract_behavior", "split": "development"},
    {"query": "list processes executing on a host", "expected": "T1057", "category": "technical_description", "split": "development"},

    # T1082 - System Information Discovery
    {"query": "determine operating system version", "expected": "T1082", "category": "technical_description", "split": "development"},
    {"query": "gather host system information", "expected": "T1082", "category": "abstract_behavior", "split": "development"},
    {"query": "identify hardware configuration", "expected": "T1082", "category": "technical_description", "split": "development"},

    # T1083 - File and Directory Discovery
    {"query": "enumerate files and folders", "expected": "T1083", "category": "paraphrased_behavior", "split": "development"},
    {"query": "search directories on a compromised host", "expected": "T1083", "category": "abstract_behavior", "split": "development"},
    {"query": "locate files on the filesystem", "expected": "T1083", "category": "technical_description", "split": "development"},

    # T1110 - Brute Force
    {"query": "guess account passwords", "expected": "T1110", "category": "paraphrased_behavior", "split": "development"},
    {"query": "attempt repeated password logins", "expected": "T1110", "category": "abstract_behavior", "split": "development"},
    {"query": "try different password combinations against an account", "expected": "T1110", "category": "paraphrased_behavior", "split": "development"},

    # T1059 - Command and Scripting Interpreter
    {"query": "execute commands through a shell", "expected": "T1059", "category": "paraphrased_behavior", "split": "development"},
    {"query": "run commands using PowerShell", "expected": "T1059", "category": "technical_description", "split": "development"},
    {"query": "use a command interpreter to execute commands", "expected": "T1059", "category": "abstract_behavior", "split": "development"},

    # T1041 - Exfiltration Over C2 Channel
    {"query": "send collected data over command and control", "expected": "T1041", "category": "paraphrased_behavior", "split": "development"},
    {"query": "transfer stolen files through a C2 channel", "expected": "T1041", "category": "multi_concept", "split": "development"},
    {"query": "exfiltrate data using an established command and control connection", "expected": "T1041", "category": "technical_description", "split": "development"},

    # T1046 - Network Service Scanning
    {"query": "scan hosts for open network services", "expected": "T1046", "category": "paraphrased_behavior", "split": "development"},
    {"query": "identify listening services on remote systems", "expected": "T1046", "category": "technical_description", "split": "development"},
    {"query": "probe a network to find running services", "expected": "T1046", "category": "paraphrased_behavior", "split": "development"},

    # T1021 - Remote Services
    {"query": "access systems through remote services", "expected": "T1021", "category": "abstract_behavior", "split": "development"},
    {"query": "use SSH as a remote service to access another system", "expected": "T1021", "category": "multi_concept", "split": "development"},

    # T1076 - Remote Desktop Protocol
    {"query": "use RDP to connect to another computer", "expected": "T1076", "category": "technical_description", "split": "development"},
]

start_time = time.perf_counter()
all_results = {}

for item in queries:
    query = item["query"]
    technique_id = item["expected"]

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

metrics = evaluate_results(queries, all_results)

print("\nOverall Metrics:")
print(metrics["overall"])

print("\nCategory Metrics:")

for category, category_metrics in metrics["by_category"].items():
    print(f"\n{category}:")
    print(category_metrics)

print("\nMacro-Averaged Category Metrics:")
print(metrics["macro_category"])

end_time = time.perf_counter()

total_time = end_time - start_time

print(f"\nTotal Benchmark Runtime: {total_time:.2f} seconds")
print(f"Total Benchmark Runtime: {total_time / 60:.2f} minutes")