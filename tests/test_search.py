import pytest

from mitre_ai_mapper.models import Technique
from mitre_ai_mapper.search import (
    get_technique,
    search_techniques
)

@pytest.fixture
def techniques():
    return [
        Technique(
            id="T1134",
            name="Access Token Manipulation",
            description="Manipulate access tokens to operate under another user.",
            url="https://attack.mitre.org/techniques/T1134/"
        ),
        Technique(
            id="T1087",
            name="Account Discovery",
            description="Discover accounts on a system or domain.",
            url="https://attack.mitre.org/techniques/T1087/"
        ),
        Technique(
            id="T1098",
            name="Account Manipulation",
            description="Modify account settings to maintain access.",
            url="https://attack.mitre.org/techniques/T1098/"
        )
    ]

# Test Suite for search_techniques
# =============================================

# Confirming Pytest is working correctly
def test_search_techniques(techniques):
    results = search_techniques(
        techniques,
        "existent_technique"
    )

    assert results == []

# Successful Search Test
def test_search_techniques_found(techniques):
    results = search_techniques(
        techniques,
        "Access Token Manipulation"
    )

    assert len(results) == 1
    assert results[0].id == "T1134"
    
# Case-Insensitive Test 
def test_search_case_insensitive(techniques):
    results = search_techniques(
        techniques,
        "access token manipulation"
    )

    assert len(results) == 1
    assert results[0].id == "T1134"

# Multiple Matches Test
def test_search_multiple_matches(techniques):
    results = search_techniques(
        techniques,
        "Account"
    )

    assert len(results) == 2

# Ordering Test
def test_search_techniques_order(techniques):
    results = search_techniques(
        techniques,
        "account"
    )

    first_description_match = next(
        (   
            index
            for index, technique in enumerate(results)
            if "account" in technique.description.lower()
            and "account" not in technique.name.lower()
        ),
        len(results)
    )
    
    for index, technique, in enumerate(results):
        if "account" in technique.name.lower():
            assert index < first_description_match




# Test Suite for get_technique
# ===================================

def test_get_technique(techniques):
    result = get_technique(techniques,"T1134")

    assert result is not None
    assert result.name == "Access Token Manipulation"

def test_get_technique_not_found(techniques):
    result = get_technique(techniques, "T99999" )

    assert result is None

