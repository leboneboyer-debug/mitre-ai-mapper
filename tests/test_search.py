import pytest

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.search import (
    get_technique,
    search_techniques,
    search_techniques_cosine,
    search_techniques_bm25f,
    search_techniques_ngrams,
    search_techniques_hybrid,
    search_techniques_weighted_hybrid
)


@pytest.fixture
def techniques():
    return [
        Technique(
            id="T1134",
            name="Access Token Manipulation",
            description="Manipulate access tokens to operate under another user.",
            url="https://attack.mitre.org/techniques/T1134/",
        ),
        Technique(
            id="T1087",
            name="Account Discovery",
            description="Discover accounts on a system or domain.",
            url="https://attack.mitre.org/techniques/T1087/",
        ),
        Technique(
            id="T1098",
            name="Account Manipulation",
            description="Modify account settings to maintain access.",
            url="https://attack.mitre.org/techniques/T1098/",
        ),
        Technique(
            id="T1178",
            name="SID-History Injection",
            description="Uses access tokens to inject in SID-history attributes",
            url="https://attack.mitre.org/techniques/T1178/",
        ),
    ]


# Test Suite for search_techniques
# =============================================


# Confirming Pytest is working correctly
def test_search_techniques(techniques):
    results = search_techniques(techniques, "existent_technique")

    assert results == []


# Successful Search Test
def test_search_techniques_found(techniques):
    results = search_techniques(techniques, "Access Token Manipulation")

    assert len(results) > 0
    assert results[0].id == "T1134"
    assert any(technique.id == "T1134" for technique in results)


# Case-Insensitive Test
def test_search_case_insensitive(techniques):
    lowercase_results = search_techniques(techniques, "access token manipulation")

    uppercase_results = search_techniques(techniques, "ACCESS TOKEN MANIPULATION")

    assert lowercase_results == uppercase_results
    assert lowercase_results[0].id == "T1134"


# Multiple Matches Test
def test_search_multiple_matches(techniques):
    results = search_techniques(techniques, "Account")

    assert len(results) == 2


# Ordering Test
def test_search_techniques_order(techniques):
    results = search_techniques(techniques, "account")

    first_description_match = next(
        (
            index
            for index, technique in enumerate(results)
            if "account" in technique.description.lower()
            and "account" not in technique.name.lower()
        ),
        len(results),
    )

    for (
        index,
        technique,
    ) in enumerate(results):
        if "account" in technique.name.lower():
            assert index < first_description_match


def test_search_multiple_words(techniques):
    results = search_techniques(techniques, "account discovery")

    assert len(results) > 0
    assert any(technique.id == "T1087" for technique in results)


def test_search_cross_field_matches(techniques):
    results = search_techniques(techniques, "manipulation access")

    assert any(technique.id == "T1098" for technique in results)


def test_search_cross_field_ordering():
    techniques = [
        Technique(
            id="T1", name="Account Access", description="Manage account access.", url=""
        ),
        Technique(
            id="T2",
            name="Account Discovery",
            description="Provides remote access.",
            url="",
        ),
        Technique(
            id="T3", name="User Discovery", description="Manage account access.", url=""
        ),
    ]

    results = search_techniques(techniques, "account access")

    assert [technique.id for technique in results] == ["T1", "T2", "T3"]


def test_search_reversed_word_order(techniques):
    results = search_techniques(techniques, "account discovery")

    expected = search_techniques(techniques, "discovery account")

    assert [technique.id for technique in results] == [
        technique.id for technique in expected
    ]


def test_search_empty_query(techniques):
    assert search_techniques(techniques, "") == []
    assert search_techniques(techniques, "   ") == []


def test_search_ranks_higher_relevance_first():
    techniques = [
        Technique(
            id="T1",
            name="Account Access",
            description="Account access management.",
            url="",
        ),
        Technique(
            id="T2",
            name="Account Discovery",
            description="Discover accounts on a system.",
            url="",
        ),
    ]

    results = search_techniques(techniques, "account access")

    assert results[0].id == "T1"


def test_search_handles_punctuation(techniques):
    results = search_techniques(techniques, "access, tokens.")

    assert results
    assert results[0].id == "T1134"


# Test Suite for search_techniques_cosine()
# ===================================
def test_cosine_search_ranks_best_match_first(techniques):
    results = search_techniques_cosine(techniques, "access token manipulation")

    assert results[0].id == "T1134"


def test_cosine_search_excludes_unrelated_techniques(techniques):
    results = search_techniques_cosine(techniques, "quantum computing")

    assert results == []


# Test Suite for search_techniques_bm25f()
# ===================================


def test_search_techniques_bm25(techniques):
    results = search_techniques_bm25f(techniques, "Account Discovery")

    assert results[0].name == "Account Discovery"


def test_priority_technique_bm25f(techniques):
    results = search_techniques_bm25f(techniques, "Access Token")

    assert results[0].name == "Access Token Manipulation"


def test_mission_technique_bm25f(techniques):
    results = search_techniques_bm25f(techniques, "quantum attacking")

    assert results == []


# Test Suite for search_techniques_ngrams()
# ===================================


def test_search_techniques_ngrams(techniques):
    results = search_techniques_ngrams(techniques, "discover accounts")

    assert results[0].name == "Account Discovery"


# Test Suite for search_techniques_hybrid()
# ===================================


def test_search_techniques_hybrid(techniques):
    results = search_techniques_hybrid(techniques, "discover accounts")

    assert results[0][0].name == "Account Discovery"

def test_search_techniques_weighted_hybrid(techniques):
    results = search_techniques_weighted_hybrid(
        techniques,
        "discover accounts")

    assert results[0][0].name == "Account Discovery"


# Test Suite for get_technique
# ===================================


def test_get_technique(techniques):
    result = get_technique(techniques, "T1134")

    assert result is not None
    assert result.name == "Access Token Manipulation"


def test_get_technique_not_found(techniques):
    result = get_technique(techniques, "T99999")

    assert result is None
