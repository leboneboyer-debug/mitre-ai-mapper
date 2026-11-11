import math

def calculate_term_frequency(string: str) -> dict[str, int]:

    terms = string.lower().split()
    frequencies = {}

    for term in terms:
        frequencies[term] = frequencies.get(term, 0) + 1

    return frequencies

def calculate_inverse_document_frequency(
    documents: list[str]
) -> dict[str, float]:

    total_docs = len(documents)
    if total_docs == 0:
        return {}

    doc_sets = [set(doc.lower().split()) for doc in documents]
    unique_terms = {term for doc in doc_sets for term in doc}

    return {
    term: math.log(
        (total_docs + 1) /
        (sum(1 for doc in doc_sets if term in doc) + 1)
    ) + 1
    for term in unique_terms
    }

def calculate_tfidf(
    document: str,
    idf_scores: dict[str, float]
) -> dict[str, float]:

    term_frequencies = calculate_term_frequency(document)
    tfidf_scores = {
        term: tf * idf_scores.get(term, 0.0)
        for term, tf in term_frequencies.items() 
    }

    return tfidf_scores

def calculate_relevance_score(
    document: str,
    query: str,
    idf_scores: dict[str, float]
) -> float:

    tfidf_scores = calculate_tfidf(document, idf_scores)

    query_terms = query.lower().split()

    if not query_terms:
        return 0.0

    relevance_score = sum(
        tfidf_scores.get(term, 0.0)
        for term in query_terms
    )

    return relevance_score







        
    
