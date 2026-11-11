from mitre_ai_mapper.search import (
    get_technique,
    search_techniques,
)

from mitre_ai_mapper.tfidf import (
    calculate_term_frequency,
    calculate_inverse_document_frequency,
    calculate_tfidf,
    calculate_relevance_score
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

    assert scores["account"] == 1.0
    assert scores["access"] == 1.0


def test_tfidf_unknown_term():
    document = "account discovery"

    idf_scores = {
        "account": 0.5
    }

    scores = calculate_tfidf(document, idf_scores)

    assert scores["account"] == 0.5
    assert scores["discovery"] == 0.0


def test_tfidf_empty_document():
    scores = calculate_tfidf("", {"account": 0.5})

    assert scores == {}

# Test Suite for calculate_tfidf()
# ===================================

def test_calculate_relevance_score():
    document = "account access account"
    query = "account access"

    idf_scores = {
        "account": 0.5,
        "access": 1.0
    }

    score = calculate_relevance_score(document, query, idf_scores)

    assert score == 2.0


def test_relevance_score_unknown_query_term():
    document = "account access"
    query = "account kerberos"

    idf_scores = {"account": 0.5, "access": 1.0}

    score = calculate_relevance_score(document, query, idf_scores)

    assert score == 0.5


def test_relevance_score_empty_query():
    score = calculate_relevance_score(
        "account access",
        "",
        {"account": 0.5, "access": 1.0}
    )

    assert score == 0.0




    