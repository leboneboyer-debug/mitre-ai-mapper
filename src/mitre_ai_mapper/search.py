import time
from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.embeddings import EmbeddingRetreiver

from mitre_ai_mapper.tfidf import (
    tokenize,
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    calculate_cosine_similarity,
)


from mitre_ai_mapper.bm25 import (
    calculate_bm25_idf,
    calculate_average_field_lengths,
    calculate_bm25f_term_frequency,
    calculate_bm25f_score,
)

from mitre_ai_mapper.bm25_index import BM25FIndex

from mitre_ai_mapper.ngrams import calculate_ngram_similarity

from mitre_ai_mapper.fusion import (
    reciprocal_rank_fusion,
    weighted_reciprocal_rank_fusion
)


# Retrieves a single technique by its exact ID, or None if not found.
def get_technique(techniques: list[Technique], technique_id: str) -> Technique | None:
    for technique in techniques:
        if technique.id == technique_id:
            return technique
    return None


# Ranks matching techniques using TF-IDF relevance scoring over name and description.
def search_techniques(techniques: list[Technique], query: str) -> list[Technique]:

    documents = [
        f"{technique.name} {technique.description}" for technique in techniques
    ]

    idf_scores = calculate_inverse_document_frequency(documents)

    scored_techniques = []

    for technique, document in zip(techniques, documents):
        score = calculate_relevance_score(document, query, idf_scores)
        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [technique for technique, score in scored_techniques if score > 0]


# Ranks matching techniques using TF-IDF cosine similarity over name and description.
def search_techniques_cosine(
    techniques: list[Technique], query: str
) -> list[Technique]:

    documents = [
        f"{technique.name} {technique.description}" for technique in techniques
    ]

    idf_scores = calculate_inverse_document_frequency(documents)

    scored_techniques = []

    for technique, document in zip(techniques, documents):
        score = calculate_cosine_similarity(document, query, idf_scores)
        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [technique for technique, score in scored_techniques if score > 0]


# Ranks matching techniques using field-weighted BM25F over name and description.
def search_techniques_bm25f(techniques: list[Technique], query: str) -> list[Technique]:

    corpus = [
        {"name": technique.name, "description": technique.description}
        for technique in techniques
    ]

    corpus_as_strings = [f"{doc['name']} {doc['description']}" for doc in corpus]

    idf_scores = calculate_bm25_idf(corpus_as_strings)
    average_lengths = calculate_average_field_lengths(corpus)

    # Control the relative importance of each filed
    field_weights = {"name": 3.0, "description": 1.0}

    # controls the strength of the normalization
    b_values = {"name": 0.75, "description": 0.75}

    # controls the term-frequency saturation
    k1 = 1.5

    query_terms = set(tokenize(query))

    scored_techniques = []

    for technique, document in zip(techniques, corpus):
        score = 0.0
        for term in query_terms:
            bm25f_tf = calculate_bm25f_term_frequency(
                document, term, average_lengths, field_weights, b_values
            )

            term_score = calculate_bm25f_score(bm25f_tf, idf_scores.get(term, 0.0), k1)

            score += term_score
        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [technique for technique, score in scored_techniques if score > 0]


# Ranks techniques by n-gram similarity between the query and technique name.
def search_techniques_ngrams(
    techniques: list[Technique], query: str
) -> list[Technique]:

    scored_techniques = []

    for technique in techniques:
        score = calculate_ngram_similarity(query, technique.name)

        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [technique for technique, score in scored_techniques if score > 0.0]


# Combines BM25F and N-Grams into a single retrival pipeline using RRF
def search_techniques_hybrid(
    techniques: list[Technique], query: str
) -> list[tuple[Technique, float]]:

    bm25_results = search_techniques_bm25f(techniques, query)
    ngram_results = search_techniques_ngrams(techniques, query)

    return reciprocal_rank_fusion([bm25_results, ngram_results])


# Combines BM25F and N-Grams using weighted reciprocal rank fusion.
def search_techniques_weighted_hybrid(
    techniques: list[Technique],
    query: str,
) -> list[tuple[Technique, float]]:

    bm25_results = search_techniques_bm25f(techniques, query)
    ngram_results = search_techniques_ngrams(techniques, query)

    return weighted_reciprocal_rank_fusion(
        [bm25_results, ngram_results],
        weights=[0.6, 0.4]
    )


# Combines BM25F and embedding retrieval with equal weights using RRF.
def search_techniques_weighted_hybrid_2(
    techniques: list[Technique],
    query: str,
    retriever: EmbeddingRetreiver
) -> list[tuple[Technique, float]]:

    bm25_results = search_techniques_bm25f(techniques, query)
    bge_results = retriever.search(query, top_k=10)

    return weighted_reciprocal_rank_fusion(
        [bm25_results, bge_results],
        weights=[0.5, 0.5]
    )


# Runs weighted RRF over a prebuilt BM25F index and embedding retriever results.
def search_techniques_weighted_hybrid_indexed(
    index: BM25FIndex,
    query: str,
    retriever: EmbeddingRetreiver,
    top_k: int = 10,
) -> list[tuple[Technique, float]]:
    """
    Same pipeline as search_techniques_weighted_hybrid_2, but BM25F runs on a
    prebuilt BM25FIndex instead of re-indexing the corpus for every query.
    """

    bm25_results = index.search(query)
    bge_results = retriever.search(query, top_k=top_k)

    return weighted_reciprocal_rank_fusion(
        [bm25_results, bge_results],
        weights=[0.4, 0.6]
    )