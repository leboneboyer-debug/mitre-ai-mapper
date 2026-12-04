import math
import re

# Small-scale NLP model
import spacy
from mitre_ai_mapper.helpers import STOPWORDS

nlp = spacy.load("en_core_web_sm", disable=["parser", "ner"])


# Tokenize words in a stirng, removing attached punctuation
def tokenize(text: str) -> list[str]:
    doc = nlp(text)
    tokens = []

    for token in doc:
        if token.is_punct or token.is_space:
            continue

        raw_lower = token.text.lower()
        lemma = token.lemma_.lower()

        if lemma.startswith(".") and len(lemma) > 1:
            lemma = lemma[1:]

        # Check both raw word and lemma in case STOPWORDS has "is" vs "be"
        if raw_lower in STOPWORDS or lemma in STOPWORDS:
            continue

        tokens.append(lemma)

    return tokens


def calculate_term_frequency(string: str) -> dict[str, int]:

    terms = tokenize(string)
    frequencies = {}

    for term in terms:
        frequencies[term] = frequencies.get(term, 0) + 1

    return frequencies


def calculate_inverse_document_frequency(documents: list[str]) -> dict[str, float]:

    total_docs = len(documents)
    if total_docs == 0:
        return {}

    doc_sets = [set(tokenize(doc)) for doc in documents]
    unique_terms = {term for doc in doc_sets for term in doc}

    return {
        term: math.log(
            (total_docs + 1) / (sum(1 for doc in doc_sets if term in doc) + 1)
        )
        + 1
        for term in unique_terms
    }


def calculate_tfidf(document: str, idf_scores: dict[str, float]) -> dict[str, float]:

    # Tokenize the document and get the total number
    tokens = tokenize(document)
    total_tokens = len(tokens)
    if total_tokens == 0:
        return {}

    # Calculate the term frequency
    tf = calculate_term_frequency(document)

    # Normalize the term frequencies
    normalized_tf = {term: frequency / total_tokens for term, frequency in tf.items()}

    # Calculate the TF-IDF using Normalized TF
    tfidf_scores = {
        term: frequency * idf_scores.get(term, 0.0)
        for term, frequency in normalized_tf.items()
    }

    return tfidf_scores


def calculate_relevance_score(
    document: str, query: str, idf_scores: dict[str, float]
) -> float:

    tfidf_scores = calculate_tfidf(document, idf_scores)

    query_terms = set(tokenize(query))

    if not query_terms:
        return 0.0

    relevance_score = sum(tfidf_scores.get(term, 0.0) for term in query_terms)

    return relevance_score


def calculate_cosine_similarity(
    document: str, query: str, idf_scores: dict[str, float]
) -> float:

    document_tf = calculate_term_frequency(document)
    query_terms = set(tokenize(query))

    document_vector = {
        term: frequency * idf_scores.get(term, 0.0)
        for term, frequency in document_tf.items()
    }

    query_vector = {term: idf_scores.get(term, 0.0) for term in query_terms}

    dot_product = sum(
        document_vector.get(term, 0.0) * weight for term, weight in query_vector.items()
    )

    doc_magnitude = math.sqrt(sum(weight**2 for weight in document_vector.values()))

    query_magnitude = math.sqrt(sum(weight**2 for weight in document_vector.values()))

    cos_sim = dot_product / (doc_magnitude * query_magnitude)
    return cos_sim
