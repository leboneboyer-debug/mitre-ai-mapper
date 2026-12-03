import math

from mitre_ai_mapper.tfidf import tokenize, calculate_term_frequency


# Computes smoothed Robertson-Sparck Jones IDF weights for all unique terms in the corpus.
def calculate_bm25_idf(corpus: list[str]) -> dict[str, float]:
    total_docs = len(corpus)
    if total_docs == 0:
        return {}

    doc_sets = [set(tokenize(doc)) for doc in corpus]
    unique_terms = {term for doc in doc_sets for term in doc}

    document_frequencies = {
        term: sum(1 for doc in doc_sets if term in doc) for term in unique_terms
    }

    bm25_idf = {
        term: math.log(
            1
            + (
                (total_docs - document_frequencies[term] + 0.5)
                / (document_frequencies[term] + 0.5)
            )
        )
        for term in unique_terms
    }

    return bm25_idf


# Computes average token lengths across the "name" and "description" fields for a corpus.
def calculate_average_field_lengths(corpus: list[dict[str, str]]) -> dict[str, float]:

    if len(corpus) == 0:
        return {}

    name_tokens = [(tokenize(doc["name"])) for doc in corpus]
    description_tokens = [tokenize(doc["description"]) for doc in corpus]

    total_1 = sum(len(tokens) for tokens in name_tokens)
    total_2 = sum(len(tokens) for tokens in description_tokens)

    name_avg = total_1 / len(name_tokens)
    description_avg = total_2 / len(description_tokens)

    avg_lengths = {"name": name_avg, "description": description_avg}

    return avg_lengths


# Computes length-normalized, field-weighted term frequency for a term across document fields.
def calculate_bm25f_term_frequency(
    document: dict[str, str],
    term: str,
    average_lengths: dict[str, float],
    field_weights: dict[str, float],
    b_values: dict[str, float],
) -> float:

    name_frequencies = calculate_term_frequency(document["name"])
    name_tf = name_frequencies.get(term, 0)

    description_frequencies = calculate_term_frequency(document["description"])
    description_tf = description_frequencies.get(term, 0)

    name_length = len(tokenize(document["name"]))
    description_length = len(tokenize(document["description"]))

    if average_lengths["name"] == 0:
        name_weighted_tf = 0
    else:
        name_denominator = (
            1
            - b_values["name"]
            + (b_values["name"] * (name_length / average_lengths["name"]))
        )

        name_weighted_tf = (field_weights["name"] * name_tf) / name_denominator

    if average_lengths["description"] == 0:
        description_weighted_tf = 0.0
    else:
        description_denominator = (
            1
            - b_values["description"]
            + (
                b_values["description"]
                * (description_length / average_lengths["description"])
            )
        )

        description_weighted_tf = (
            field_weights["description"] * description_tf
        ) / description_denominator

    bm25f_tf = name_weighted_tf + description_weighted_tf

    return bm25f_tf


# Computes the final saturated BM25F score for a term from weighted TF, IDF, and k1.
def calculate_bm25f_score(bm25f_tf: float, idf: float, k1: float) -> float:

    numerator = (k1 + 1) * bm25f_tf
    denominator = k1 + bm25f_tf

    bm25f_score = idf * (numerator / denominator)
    return bm25f_score