from mitre_ai_mapper.loader import load_attack_data, parse_techniques
from mitre_ai_mapper.search import search_techniques, search_techniques_cosine
from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    tokenize
)

data = load_attack_data("data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

documents = [
    f"{technique.name} {technique.description}"
    for technique in techniques
]

idf_scores = calculate_inverse_document_frequency(documents)

expected = {
    "dump credentials": "T1003",
    "discover accounts": "T1087",
    "modify access tokens": "T1134"
}

for query, technique_id in expected.items():
    technique = next(
        (t for t in techniques if t.id == technique_id),
        None
    )

    print(f"\nQuery: {query}")

    if technique is None:
        print(f"{technique_id} not found in dataset")
        continue

    query_terms = set(tokenize(query))
    document_terms = set(
        tokenize(f"{technique.name} {technique.description}")
    )

    print(f"Technique: {technique.name}")
    print(f"Query terms: {query_terms}")
    print(f"Matching terms: {query_terms & document_terms}")
    print(f"Missing terms: {query_terms - document_terms}")

    score = calculate_relevance_score(
    f"{technique.name} {technique.description}",
    query,
    idf_scores
    )

    print(f"Expected technique score: {score:.6f}")

    results = search_techniques(techniques, query)

    print("\nTop 5 results:")

    for result in results[:5]:
        score = calculate_relevance_score(
            f"{result.name} {result.description}",
            query,
            idf_scores
        )

        print(f"{result.id} | {result.name} | {score:.6f}")
    
    candidates = [technique] + results[:5]

    print("\nScoring breakdown:")

    for candidate in candidates:
        document = f"{candidate.name} {candidate.description}"

        tokens = tokenize(document)
        frequencies = calculate_term_frequency(document)

        contributions = {
            term: (
                frequencies.get(term, 0) / len(tokens)
            ) * idf_scores.get(term, 0.0)
            for term in set(tokenize(query))
        }

        print(f"\n{candidate.id} | {candidate.name}")
        print(f"Document length: {len(tokens)}")
        print(f"Term frequencies: {frequencies}")
        print(f"Query contributions: {contributions}")
    
    cosine_results = search_techniques_cosine(
        techniques,
        query
    )

    print("\nCosine Similarity — Top 5:")

    for rank, result in enumerate(cosine_results[:5], start=1):
        print(f"{rank}. {result.id} | {result.name}")

    expected_rank = next(
        (
            rank
            for rank, result in enumerate(cosine_results, start=1)
            if result.id == technique_id
        ),
        None
    )

    print(f"Expected technique rank: {expected_rank}")
