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
    calculate_average_field_lengths,
    calculate_bm25f_term_frequency,
    calculate_bm25f_score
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

# Test Suite for bm25_term_frequency()
# ===================================

def test_bm25f_term_frequency():
    document = {
        "name": "Account Discovery",
        "description": "Discover accounts on a system"
    }

    average_lengths = {
        "name": 2.0,
        "description": 5.0
    }

    field_weights = {
        "name": 3.0,
        "description": 1.0
    }

    b_values = {
        "name": 0.75,
        "description": 0.75
    }

    score = calculate_bm25f_term_frequency(
        document,
        "account",
        average_lengths,
        field_weights,
        b_values
    )

    assert score > 0

def test_name_match_has_higher_weight():
    average_lengths = {
        "name": 2.0,
        "description": 5.0
    }

    field_weights = {
        "name": 3.0,
        "description": 1.0
    }

    b_values = {
        "name": 0.75,
        "description": 0.75
    }

    name_match = {
        "name": "Account Discovery",
        "description": "Identify users on a system"
    }

    description_match = {
        "name": "System Information Discovery",
        "description": "Discover accounts on a system"
    }

    name_score = calculate_bm25f_term_frequency(
        name_match, "account", average_lengths, field_weights, b_values
    )

    description_score = calculate_bm25f_term_frequency(
        description_match, "account", average_lengths, field_weights, b_values
    )

    assert name_score > description_score

def test_bm25f_empty_description():
    document = {
        "name": "Account Discovery",
        "description": ""
    }

    average_lengths = {
        "name": 2.0,
        "description": 0.0
    }

    field_weights = {
        "name": 3.0,
        "description": 1.0
    }

    b_values = {
        "name": 0.75,
        "description": 0.75
    }

    score = calculate_bm25f_term_frequency(
        document, "account", average_lengths, field_weights, b_values
    )

    assert score > 0

def test_bm25f_empty_name():
    document = {
        "name": "",
        "description": "Discover accounts on a system"
    }

    average_lengths = {
        "name": 0.0,
        "description": 5.0
    }

    field_weights = {
        "name": 3.0,
        "description": 1.0
    }

    b_values = {
        "name": 0.75,
        "description": 0.75
    }

    score = calculate_bm25f_term_frequency(
        document, "account", average_lengths, field_weights, b_values
    )

    assert score > 0

# Test Suite for calculate_bm25_score()
# ===================================

def test_bm25_score():
    score = calculate_bm25f_score(
        bm25f_tf = 2.4,
        idf = 2.0,
        k1 = 1.5
    )

    assert score > 0

def test_bm25_score():
    score1 = calculate_bm25f_score(
        bm25f_tf = 2.0,
        idf = 0.8,
        k1 = 1.5
    )

    score2 = calculate_bm25f_score(
        bm25f_tf = 4.0,
        idf = 0.8,
        k1 = 1.5
    )

    assert score2 > score1
    assert score2 < score1 * 2



    