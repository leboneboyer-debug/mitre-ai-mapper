STOPWORDS = {
    "a",
    "an",
    "the",
    "their"
    "'s"
    "and",
    "or",
    "but",
    "if",
    "it",
    "then",
    "else",
    "when",
    "at",
    "by",
    "for",
    "may"
    "with",
    "about",
    "against",
    "between",
    "into",
    "through",
    "during",
    "before",
    "after",
    "above",
    "below",
    "to",
    "from",
    "up",
    "down",
    "in",
    "out",
    "on",
    "of"
    "off",
    "over",
    "under",
    "again",
    "further",
    "once",
    "here",
    "there",
    "all",
    "any",
    "both",
    "each",
    "few",
    "more",
    "most",
    "other",
    "some",
    "such",
    "no",
    "nor",
    "not",
    "only",
    "own",
    "same",
    "so",
    "than",
    "that"
    "too",
    "very",
    "can",
    "will",
    "just",
    "should",
    "now",
    "using",
    "via",
    "within",
    "across",
}

SYNONYMS = {
    # Discovery actions
    "enumerate": "discover",
    "identify": "discover",
    "listing": "discover",
    "list": "discover",
    "locate": "discover",
    # Credential actions
    "extract": "obtain",
    "retrieve": "obtain",
    "dump": "obtain",
    "acquire": "obtain",
    # Modification actions
    "alter": "modify",
    "change": "modify",
    "manipulate": "modify",
}


def remove_stopwords(text: str) -> list[str]:
    return [word for word in text.lower().split() if word not in STOPWORDS]


def normalize_cybersecurity_terms(text: str) -> list[str]:
    return [SYNONYMS.get(word, word) for word in text.lower().split()]

def _unwrap_result(result):
    if isinstance(result, tuple):
        return result[0]
    return result