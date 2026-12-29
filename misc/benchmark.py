import time
import argparse
from pathlib import Path

def parse_args():
    parser = argparse.ArgumentParser(
        description="Evaluate MITRE ATT&CK retrieval performance."
    )

    parser.add_argument(
        "--include-test",
        action="store_true",
        help="Include the held-out test split in the benchmark."
    )

    return parser.parse_args()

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
from mitre_ai_mapper.fusion import conditional_rerank
from mitre_ai_mapper.embeddings import EmbeddingRetreiver
from mitre_ai_mapper.eval import evaluate_results, compare_top1_predictions
from mitre_ai_mapper.queries.retrieval_queries import ALL_QUERIES


from mitre_ai_mapper.reranker import TechniqueReranker
from mitre_ai_mapper.reranker_cache import RerankCache

data = load_attack_data("../data/raw/enterprise-attack-20.2.json")
techniques = parse_techniques(data)

start_time = time.perf_counter()

# BM25 Index Class with Metedata Fields
bm25_index = BM25FIndex(
    techniques, 
    fields=(
        "name", 
        "description", 
        "tactics",  
        "data_sources",
        "procedures"))

# BGE Retreiever

print(f"\n{'=' * 50}")
print(f"LOADING DENSE EMBEDDING MODEL")
print(f"{'=' * 50}")
bge_retriever = EmbeddingRetreiver()
bge_retriever.index_techniques(techniques)

print("\n")

# Persistent Storage For Cross-Encoder Reranker (stores)
# stores (query, technique) pairs and re-calls their scores
# reducing inference time
cache = RerankCache(
    Path("../data/cache/rerank_scores.db")
)

# Cross Encoding Reranker
# Reranks the results of the BM25f + BGE Pipeline

print(f"\n{'=' * 50}")
print(f"LOADING CROSS-ENCODER RERANKER")
print(f"{'=' * 50}")
reranker = TechniqueReranker(
    model_name="BAAI/bge-reranker-base",
    device="cpu",
    max_length=512,
    cache=cache
)

# Measuring diagnostics where WRRF is wrong, but CE reranker is right and vice versa
diagnostics = []
intervention_diagnostics = []

# Reset reranker statistics
reranker.reset_stats()

documents = [f"{technique.name} {technique.description}" for technique in techniques]

idf_scores = calculate_inverse_document_frequency(documents)

args = parse_args()

queries = [
    item for item in ALL_QUERIES
    if item["split"] in ("development", "validation")
]

if args.include_test:
    queries += [
        item for item in ALL_QUERIES
        if item["split"] == "test"
    ]

all_results = {}
hybrid_results = {}

reranker_changes = 0
reranker_agreements = 0

for item in queries:
    query = item["query"]
    technique_id = item["expected"]
    category_type = item["category"]
    split_name = item["split"]

    technique = next((t for t in techniques if t.id == technique_id), None)

    if technique is None:
        if split_name != "test":
            print(f"{technique_id} not found in dataset")
        continue
    
    weighted_hybrid_bge_results = search_techniques_weighted_hybrid_indexed(bm25_index, query, bge_retriever, top_k=100)
    
    # Re-ranking the results using a cross-encoder reranker
    conditional_results, reranker_intervened = conditional_rerank(
        query,
        weighted_hybrid_bge_results,
        reranker=reranker,
        top_n=10,
        category=category_type
    )

    comaparison = compare_top1_predictions(
        expected_technique_id=technique_id,
        wrrf_results=weighted_hybrid_bge_results,
        conditional_results=conditional_results
    )

    # Capture original and final top-1 predictions
    wrrf_top1 = weighted_hybrid_bge_results[0][0] if weighted_hybrid_bge_results else None
    conditional_top1 = (
        conditional_results[0][0] if conditional_results else None
    )

    if reranker_intervened:

        wrrf_correct = (
            wrrf_top1 is not None
            and wrrf_top1.id == technique_id
        )

        conditional_correct = (
            conditional_top1 is not None
            and conditional_top1.id == technique_id
        )

        if not wrrf_correct and conditional_correct:
            outcome = "CORRECTION"

        elif wrrf_correct and not conditional_correct:
            outcome = "REGRESSION"

        else:
            outcome = "STILL_WRONG"

        # Find expected technique's rank in both rankings
        wrrf_expected_rank = next(
            (
                rank
                for rank, (technique, _) in enumerate(
                    weighted_hybrid_bge_results, start=1
                )
                if technique.id == technique_id
            ),
            None
        )

        conditional_expected_rank = next(
            (
                rank
                for rank, (technique, _) in enumerate(
                    conditional_results, start=1
                )
                if technique.id == technique_id
            ),
            None
        )

        intervention_diagnostics.append({
            "query": query,
            "category": category_type,
            "expected_id": technique_id,
            "wrrf_top1": wrrf_top1.id if wrrf_top1 else None,
            "conditional_top1": (
                conditional_top1.id if conditional_top1 else None
            ),
            "wrrf_expected_rank": wrrf_expected_rank,
            "conditional_expected_rank": conditional_expected_rank,
            "outcome": outcome
        })

    diagnostics.append(comaparison)

    if reranker_intervened:
        reranker_changes += 1
    else:
        reranker_agreements += 1

    # Store results in a format compatible with evaluate_results()
    all_results[query] = conditional_results
    hybrid_results[query] = weighted_hybrid_bge_results

    if split_name != "test":
        print(f"\nQuery: {query}")
        print(f"Category Type: {category_type}")
        print(f"Technique: {technique.name}")

        query_terms = set(tokenize(query))
        print(f"Query terms: {query_terms}")

        print("\nBM25F + BGE — Top 10:")

        for rank, (result_technique, score) in enumerate(weighted_hybrid_bge_results[:10], start=1):
            print(
                f"{rank}. {result_technique.id} | "
                f"{result_technique.name} | "
                f"Score: {score:.6f}"
            )

        expected_rank1 = next(
            (
                rank
                for rank, (result_technique, _) in enumerate(weighted_hybrid_bge_results, start=1)
                if result_technique.id == technique_id
            ),
            None,
        )

        print(f"Expected technique rank: {expected_rank1}")

        print("\nBM25F + BGE + Cross-Encoder — Top 5:")

        for rank, (result_technique, score) in enumerate(conditional_results[:5], start=1):
            print(
                f"{rank}. {result_technique.id} | "
                f"{result_technique.name} | "
                f"Score: {score:.6f}"
            )

        expected_rank = next(
            (
                rank
                for rank, (result_technique, _) in enumerate(conditional_results, start=1)
                if result_technique.id == technique_id
            ),
            None,
        )

        print(f"Expected technique rank: {expected_rank}")

splits_to_evaluate = ["development", "validation"]

if args.include_test:
    splits_to_evaluate.append("test")

for split_name in splits_to_evaluate:
    evaluation_hybrid = evaluate_results(
        queries,
        hybrid_results,
        split=split_name,
    )

    print(f"\n{'=' * 50}")
    print(f"{split_name.upper()} RESULTS (NO RERANKER)")
    print(f"{'=' * 50}")

    if split_name == "test":
        print("\nTest Category Metrics:")


        for category, metrics in evaluation_hybrid["by_category"].items():
            print(f"\n{category}")
            print(f"  Query Count: {metrics['query_count']}")
            print(f"  Top-1:       {metrics['top_1']:.4f}")
            print(f"  Top-5:       {metrics['top_5']:.4f}")
            print(f"  MRR:         {metrics['mrr']:.4f}")

        print("\nOverall")
        print(f"  Query Count: {evaluation_hybrid['overall']['query_count']}")
        print(f"  Top-1:       {evaluation_hybrid['overall']['top_1']:.4f}")
        print(f"  Top-5:       {evaluation_hybrid['overall']['top_5']:.4f}")
        print(f"  MRR:         {evaluation_hybrid['overall']['mrr']:.4f}")

    else:
        # Development and validation retain detailed aggregate reporting.
        print("Overall:", evaluation_hybrid["overall"])
        print("By Category:", evaluation_hybrid["by_category"])
        print("Macro Category:", evaluation_hybrid["macro_category"])

    evaluation = evaluate_results(
        queries,
        all_results,
        split=split_name,
    )

    print(f"\n{'=' * 50}")
    print(f"{split_name.upper()} RESULTS")
    print(f"{'=' * 50}")

    if split_name == "test":
        print("\nTest Category Metrics:")


        for category, metrics in evaluation["by_category"].items():
            print(f"\n{category}")
            print(f"  Query Count: {metrics['query_count']}")
            print(f"  Top-1:       {metrics['top_1']:.4f}")
            print(f"  Top-5:       {metrics['top_5']:.4f}")
            print(f"  MRR:         {metrics['mrr']:.4f}")

        print("\nOverall")
        print(f"  Query Count: {evaluation['overall']['query_count']}")
        print(f"  Top-1:       {evaluation['overall']['top_1']:.4f}")
        print(f"  Top-5:       {evaluation['overall']['top_5']:.4f}")
        print(f"  MRR:         {evaluation['overall']['mrr']:.4f}")

    else:
        # Development and validation retain detailed aggregate reporting.
        print("Overall:", evaluation["overall"])
        print("By Category:", evaluation["by_category"])
        print("Macro Category:", evaluation["macro_category"])

print("\nEXACT vs PARENT-LEVEL")
for split_name in splits_to_evaluate:
    items = [q for q in queries if q["split"] == split_name]
    for label, results in (("hybrid", hybrid_results), ("reranked", all_results)):
        for level, key in (("exact", lambda i: i), ("parent", lambda i: i.split(".")[0])):
            hits = {1: 0, 5: 0, 10: 0}
            for q in items:
                found = [key(t.id) for t, _ in results.get(q["query"], [])[:10]]
                for k in hits:
                    hits[k] += key(q["expected"]) in found[:k]
            print(f"{split_name:12} {label:9} {level:7}",
                  "  ".join(f"top{k}={v / len(items):.1%}" for k, v in hits.items()))

end_time = time.perf_counter()

total_time = end_time - start_time

corrections = sum(
    result["outcome"] == "correction"
    for result in diagnostics
)

regressions = sum(
    result["outcome"] == "regression"
    for result in diagnostics
)

unchanged_correct = sum(
    result["outcome"] == "unchanged_correct"
    for result in diagnostics
)

unchanged_errors = sum(
    result["outcome"] == "unchanged_error"
    for result in diagnostics
)

no_predictions = sum(
    result["outcome"] == "no_prediction"
    for result in diagnostics
)

net_improvement = corrections - regressions
interventions = corrections + regressions

rerank_stats = reranker.get_stats()

print("\n--- Reranker Statistics ---")

print(f"Cache Hits:       {rerank_stats['cache_hits']}")
print(f"Cache Misses:     {rerank_stats['cache_misses']}")

print(f"Inference Count:  {rerank_stats['inference_count']}")
print(f"Inference Calls:  {rerank_stats['inference_calls']}")

print(
    f"Inference Time:   "
    f"{rerank_stats['inference_time']:.2f} seconds"
)

print("\nCONDITIONAL RERANKING DIAGNOSTICS")
print("=" * 50)

print(f"Conditional Agrements:       {reranker_agreements}")
print(f"Conditional Changes:         {reranker_changes}")
print(f"Corrections:        {corrections}")
print(f"Regressions:        {regressions}")
print(f"Unchanged correct:  {unchanged_correct}")
print(f"Unchanged errors:   {unchanged_errors}")
print(f"No predictions:     {no_predictions}")

if interventions:
    correction_rate = corrections / interventions
    regression_rate = regressions / interventions

    print(f"Correction rate: {correction_rate:.2%}")
    print(f"Regression rate: {regression_rate:.2%}")

print(f"\nNet improvement:    {net_improvement:+d}")

print("\n" + "=" * 80)
print("PER-QUERY CONDITIONAL RERANKING DIAGNOSTICS")
print("=" * 80)

for i, result in enumerate(intervention_diagnostics, start=1):

    print(f"\nIntervention {i}")
    print("-" * 60)

    print(f"Query: {result['query']}")
    print(f"Category: {result['category']}")

    print(f"Expected Technique: {result['expected_id']}")
    print(f"WRRF Top-1: {result['wrrf_top1']}")
    print(f"CE Top-1: {result['conditional_top1']}")

    print(
        f"Expected Rank: "
        f"{result['wrrf_expected_rank']} -> "
        f"{result['conditional_expected_rank']}"
    )

    print(f"Outcome: {result['outcome']}")

print("\nBenchmark Runtime")
print("=" * 50)
print(f"\nTotal Benchmark Runtime: {total_time:.2f} seconds")
print(f"Total Benchmark Runtime: {total_time / 60:.2f} minutes")