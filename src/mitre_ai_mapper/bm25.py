import math
from mitre_ai_mapper.tfidf import (
    tokenize
)

def calculate_bm25_idf(corpus: list[str]) -> dict[str, float]:
    total_docs = len(corpus)
    if total_docs == 0:
        return {}
    
    doc_sets = [set(tokenize(doc)) for doc in corpus]
    unique_terms = {term for doc in doc_sets for term in doc}

    document_frequencies = {
        term: sum(1 for doc in doc_sets if term in doc)
        for term in unique_terms
    }

    bm25_idf = {
        term: math.log(
            1 + (
                (total_docs - document_frequencies[term] + 0.5) /
                (document_frequencies[term] + 0.5)
            )
        )
        for term in unique_terms
    }

    return bm25_idf

    






