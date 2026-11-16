import pytest
import math
from mitre_ai_mapper.search import (
    get_technique,
    search_techniques,
)

from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_tfidf,
    calculate_cosine_similarity,
    calculate_relevance_score,
    tokenize
)

from mitre_ai_mapper.bm25 import (
    calculate_bm25_idf,
    calculate_average_field_lengths
)

# Test Suite for calculate_bm25_idf()
# ===================================

def test_empty_bm25():
    corpus = []

    bm25_idf = calculate_bm25_idf(corpus)

    assert bm25_idf == {}

def test_document_comparison():
    corpus = [
        "The cat in the hat",
        "The hat on the mat",
        "The mat under the cat"
    ]

    bm25_idf = calculate_bm25_idf(corpus)


    assert bm25_idf["the"] < bm25_idf["in"]

def test_calculate_bm25_idf():
    corpus = [
        "The cat in the hat",
        "The hat on the mat",
        "The mat under the cat"
    ]

    bm25_idf = calculate_bm25_idf(corpus)

    assert math.isclose(bm25_idf["cat"], 0.4700036292)

def test_bm25_technique_name():
    corpus = [
        "Account Discovery Happens when an account is discovered"
    ]

    bm25_idf = calculate_bm25_idf(corpus)

    assert math.isclose(bm25_idf["account"], 0.28768207, abs_tol=1e-7)

# Test Suite for calculate_average_field_lengths()
# ===================================

def test_average_name_length():
    corpus = [
        {
            "name": "Credential Dumping",
            "description": "Extract credentials from a system"
        },
        {
            "name": "Account Discovery",
            "description": "Identify accounts on a system"
        }
    ]

    token_count = calculate_average_field_lengths(corpus)

    assert token_count["name"] == 2

def test_average_description_length():
    corpus = [
        {
            "name": "Credential Dumping",
            "description": "Extract credentials from a system"
        },
        {
            "name": "Account Discovery",
            "description": "Identify accounts on a system"
        }
    ]

    token_count = calculate_average_field_lengths(corpus)

    assert token_count["description"] == 5

def test_empty_length():
    corpus = []
    token_count = calculate_average_field_lengths(corpus)
    assert token_count == {}






    