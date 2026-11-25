from mitre_ai_mapper.helpers import remove_stopwords, normalize_cybersecurity_terms


# Test Suite for remove_stopwords()
# ==================================
def test_remove_stopwords():
    assert remove_stopwords("enumerate the user accounts") == [
        "enumerate",
        "user",
        "accounts",
    ]


def test_remove_stopwords_preserves_cybersecurity_terms():
    assert remove_stopwords("discover local user accounts") == [
        "discover",
        "local",
        "user",
        "accounts",
    ]


def test_remove_stopwords_with_punctuation():
    assert remove_stopwords("discover the accounts, and users.") == [
        "discover",
        "accounts,",
        "users.",
    ]


# Test Suite for normalize_cybersecurity_terms()
# ==================================


def test_remove_stopwords_empty_input():
    assert remove_stopwords("") == []


def test_normalize_cybersecurity_terms():
    assert normalize_cybersecurity_terms("enumerate user accounts") == [
        "discover",
        "user",
        "accounts",
    ]


def test_normalize_multiple_synonyms():
    assert normalize_cybersecurity_terms("identify and enumerate accounts") == [
        "discover",
        "and",
        "discover",
        "accounts",
    ]


def test_normalize_unrecognized_terms():
    assert normalize_cybersecurity_terms("modify access tokens") == [
        "modify",
        "access",
        "tokens",
    ]


def test_normalize_empty_input():
    assert normalize_cybersecurity_terms("") == []
