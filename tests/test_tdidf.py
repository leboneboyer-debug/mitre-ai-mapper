import pytest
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

# Test Suite for calculate_term_frequency()
# ===================================

def test_repeated_terms():
    string = "This is a string in a string"
    terms = calculate_term_frequency(string)

    assert terms["string"] == 2

def test_case_insensitive_terms():
    string = "String is the name and string is the game"
    terms = calculate_term_frequency(string)

    assert terms["string"] == 2

def test_empty_string_terms():
    string = ""
    terms = calculate_term_frequency(string)

    assert terms == {}

def test_term_frequency_ignores_punctuation():
    text = "Account access, account discovery."

    frequencies = calculate_term_frequency(text)

    assert frequencies["account"] == 2
    assert frequencies["access"] == 1
    assert frequencies["discovery"] == 1

def test_term_frequency_with_dot_prefixed_filename():
    text = "The attacker modified .bashrc."

    frequencies = calculate_term_frequency(text)

    assert frequencies["bashrc"] == 1

# Test Suite for calculate_inverse_document_frequency()
# ===================================

def test_common_versus_uncommon():
    corpus = [
        "That cat in the hat",
        "That hat on the mat",
        "That mat under the cat"
    ]

    idf = calculate_inverse_document_frequency(corpus)

    assert idf["in"] > idf["cat"]

def test_case_insensitive_docs():
    corpus = [
        "That cat in the hat",
        "that hat on the mat",
        "tHat mat under the cat"
    ]

    idf = calculate_inverse_document_frequency(corpus)

    assert idf["that"] == 1.0

def test_empty_documents():
    corpus = []

    idf = calculate_inverse_document_frequency(corpus)

    assert idf == {}

def test_idf_with_empty_document():
    corpus = [
        "account access",
        "",
        "remote access"
    ]

    idf = calculate_inverse_document_frequency(corpus)

    assert idf["access"] > 0.0
    assert idf["account"] > 0.0

# Test Suite for calculate_tfidf()
# ===================================


def test_calculate_tfidf():
    document = "account access account"

    idf_scores = {
        "account": 0.5,
        "access": 1.0
    }

    scores = calculate_tfidf(document, idf_scores)

    assert scores["account"] == 1 / 3
    assert scores["access"] == 1 / 3


def test_tfidf_unknown_term():
    document = "account discovery"

    idf_scores = {
        "account": 0.5
    }

    scores = calculate_tfidf(document, idf_scores)

    assert scores["account"] == 0.25
    assert scores["discovery"] == 0.0


def test_tfidf_empty_document():
    scores = calculate_tfidf("", {"account": 0.5})

    assert scores == {}

# Test Suite for calculate_relevance_score()
# ===================================

def test_calculate_relevance_score():
    document = "account access account"
    query = "account access"

    idf_scores = {
        "account": 0.5,
        "access": 1.0
    }

    score = calculate_relevance_score(document, query, idf_scores)

    assert score == 2 / 3


def test_relevance_score_unknown_query_term():
    document = "account access"
    query = "account kerberos"

    idf_scores = {"account": 0.5, "access": 1.0}

    score = calculate_relevance_score(document, query, idf_scores)

    assert score == 0.25


def test_relevance_score_empty_query():
    score = calculate_relevance_score(
        "account access",
        "",
        {"account": 0.5, "access": 1.0}
    )

    assert score == 0.0

def test_repeated_query_terms_do_not_inflate_score():
    document = "account access"
    idf_scores = {
        "account": 2.0,
        "access": 3.0
    }

    normal_score = calculate_relevance_score(
        document, "account access", idf_scores
    )

    repeated_score = calculate_relevance_score(
        document, "account account account access", idf_scores
    )

    assert repeated_score == normal_score

# Test Suite for calculate_cosine_similarity()
# ===================================

def test_cosine_similarity_identical_document_and_query():
    document = "account access"
    query = "account access"
    idf_scores = {
        "account": 2.0,
        "access": 3.0
    }

    score = calculate_cosine_similarity(
        document, query, idf_scores
    )

    assert score == pytest.approx(1.0)

# Test Suite for tokenize()
# ===================================

def test_tokenize():
    sentence = "dumping credentials"

    tokens = tokenize(sentence)

    assert tokens == ["dump", "credential"]

def test_tokenize_with_lemmazation():
    sentence = "192.10.13.15."

    tokens = tokenize(sentence)

    assert tokens == ["192.10.13.15"]

def test_tokenize_dot_prefixed_filename():
    assert tokenize(".bashrc") == ["bashrc"]





    