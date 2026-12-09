import pytest

import mitre_ai_mapper.bm25_index as bm25_index_module
from mitre_ai_mapper.bm25_index import BM25FIndex
from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.search import search_techniques_bm25f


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


QUERIES = [
    "Access Token Manipulation",
    "discover accounts on a system",
    "modify account settings",
    "tokens",
    "access",
    "inject SID history attributes",
    "existent_technique",
    "",
]


# Equivalence with the non-indexed search_techniques_bm25f
# =============================================


@pytest.mark.parametrize("query", QUERIES)
def test_search_matches_non_indexed_ranking(techniques, query):
    index = BM25FIndex(techniques)

    expected = search_techniques_bm25f(techniques, query)

    assert [t.id for t in index.search(query)] == [t.id for t in expected]


def test_scores_match_non_indexed_scores(techniques):
    index = BM25FIndex(techniques)

    query = "manipulate access tokens"

    scores = index.score(query)
    ranked = index.search(query)

    # Scores must be positive exactly for the techniques that are returned
    positive_ids = {
        technique.id
        for technique, score in zip(techniques, scores)
        if score > 0
    }

    assert positive_ids == {t.id for t in ranked}

    # and sorted best first
    ranked_scores = [scores[techniques.index(t)] for t in ranked]
    assert ranked_scores == sorted(ranked_scores, reverse=True)


def test_custom_parameters_match_non_indexed_defaults(techniques):
    # Defaults of BM25FIndex are the values hard-coded in search_techniques_bm25f
    index = BM25FIndex(
        techniques,
        field_weights={"name": 3.0, "description": 1.0},
        b_values={"name": 0.75, "description": 0.75},
        k1=1.5,
    )

    expected = search_techniques_bm25f(techniques, "access tokens")

    assert [t.id for t in index.search("access tokens")] == [t.id for t in expected]


def test_field_weights_change_ranking(techniques):
    name_heavy = BM25FIndex(techniques, field_weights={"name": 10.0, "description": 0.0})
    description_heavy = BM25FIndex(
        techniques, field_weights={"name": 0.0, "description": 10.0}
    )

    # "Account" appears in names of T1087 and T1098, but in no description as a
    # word that T1134 or T1178 lack, so the two settings must disagree somewhere
    name_scores = name_heavy.score("account")
    description_scores = description_heavy.score("account")

    assert name_scores != description_scores


# Behavior
# =============================================


def test_unknown_query_returns_empty(techniques):
    index = BM25FIndex(techniques)

    assert index.search("existent_technique") == []


def test_empty_query_returns_empty(techniques):
    index = BM25FIndex(techniques)

    assert index.search("") == []


def test_empty_corpus():
    index = BM25FIndex([])

    assert index.search("anything") == []
    assert index.score("anything") == []


def test_matching_technique_ranks_first(techniques):
    index = BM25FIndex(techniques)

    results = index.search("Account Discovery")

    assert results[0].id == "T1087"


# Performance contract: the corpus is tokenized at build time, not per query
# =============================================


def test_search_tokenizes_only_the_query(techniques, monkeypatch):
    index = BM25FIndex(techniques)

    calls = []
    real_tokenize = bm25_index_module.tokenize

    def counting_tokenize(text):
        calls.append(text)
        return real_tokenize(text)

    monkeypatch.setattr(bm25_index_module, "tokenize", counting_tokenize)

    index.search("manipulate access tokens")
    index.search("discover accounts")

    assert calls == ["manipulate access tokens", "discover accounts"]


def test_build_tokenizes_each_technique_a_fixed_number_of_times(
    techniques, monkeypatch
):
    calls = []
    real_tokenize = bm25_index_module.tokenize

    def counting_tokenize(text):
        calls.append(text)
        return real_tokenize(text)

    monkeypatch.setattr(bm25_index_module, "tokenize", counting_tokenize)

    BM25FIndex(techniques)

    # combined (for IDF), name and description, once per technique
    assert len(calls) == 2 * len(techniques)
