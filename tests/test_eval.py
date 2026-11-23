import pytest

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.eval import evaluate_retrieval

from mitre_ai_mapper.search import (
    search_techniques,
    search_techniques_bm25f,
    search_techniques_cosine,
    search_techniques_hybrid,
    search_techniques_ngrams,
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


def test_evaluate_retrival_top_1(techniques):
    expected = {"discover accounts": "T1087"}

    def mock_search(techniques, query):
        return [
            Technique(
                id="T1087",
                name="Account Discovery",
                description="Discover accounts on a system or domain.",
                url="https://attack.mitre.org/techniques/T1087/",
            ),
            Technique(
                id="T1136",
                name="Create Account",
                description="Create a new account",
                url="https://attack.mitre.org/techniques/T1136/",
            ),
        ]

    results = evaluate_retrieval(techniques, expected, mock_search)

    assert results["top_1"] == 1.0
    assert results["top_5"] == 1.0
    assert results["mrr"] == 1.0


def test_evaluate_retrieval_top_5(techniques):
    expected = {"discover accounts": "T1087"}

    def mock_search(techniques, query):
        return [
            Technique("T1134", "Access Token Manipulation", "Description", "url"),
            Technique("T1136", "Create Account", "Description", "url"),
            Technique("T1087", "Account Discovery", "Description", "url"),
        ]

    results = evaluate_retrieval(techniques, expected, mock_search)

    assert results["top_1"] == 0.0
    assert results["top_5"] == 1.0
    assert results["mrr"] == 1 / 3

def test_evaluate_retrieval_missing(techniques):
    expected = {
        "discover accounts": "T1087"
    }

    def mock_search(techniques, query):
        return [
            Technique("T1134", "Access Token Manipulation", "Description", "url"),
            Technique("T1136", "Create Account", "Description", "url"),
        ]

    results = evaluate_retrieval(techniques, expected, mock_search)

    assert results["top_1"] == 0.0
    assert results["top_5"] == 0.0
    assert results["mrr"] == 0.0
