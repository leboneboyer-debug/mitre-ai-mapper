import math
from mitre_ai_mapper.ngrams import (
    generate_ngrams,
    calculate_ngram_similarity,
)


def test_trigrams():
    text = "discovery"
    trigrams = generate_ngrams(text, n=3)

    assert trigrams == ["dis", "isc", "sco", "cov", "ove", "ver", "ery"]


def test_short_trigram():
    text = "AI"
    trigrams = generate_ngrams(text, n=3)

    assert trigrams == []


def test_bigrams():
    text = "discover"
    bigrams = generate_ngrams(text, n=2)

    assert bigrams == ["di", "is", "sc", "co", "ov", "ve", "er"]


# Test Suite for calculate_ngram_similarity()


def test_ngram_similarity():
    query = "discover"
    document = "Account Discovery"

    similarity = calculate_ngram_similarity(query, document)

    assert math.isclose(similarity, 0.857142857)


def test_ngram_nosimilarity():
    query = "discover"
    document = "Bypass User Account Control"

    similarity = calculate_ngram_similarity(query, document)

    assert similarity == 0.0


def test_ngram_noquery():
    query = ""
    document = "Bypass User Account Control"

    similarity = calculate_ngram_similarity(query, document)

    assert similarity == 0.0


def test_ngram_multiple_query_words():
    query = "discover accounts"
    document = "Account Discovery"

    similarity = calculate_ngram_similarity(query, document)

    assert math.isclose(similarity, 0.84523809, abs_tol=1e-7)


def test_ngram_unrelated_query_term():
    query = "discover quantum"
    document = "Account Discovery"

    similarity = calculate_ngram_similarity(query, document)

    assert similarity < 0.5
