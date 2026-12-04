STOPWORDS = {
    # Articles & Determiners
    "a", "an", "the", "this", "that", "these", "those",
    "all", "any", "both", "each", "few", "more", "most",
    "other", "some", "such", "no", "nor", "not", "only",
    "own", "same", "so", "than", "too", "very",

    # Pronouns & Possessives
    "it", "its", "they", "them", "their", "theirs",
    "he", "him", "his", "she", "her", "hers",
    "we", "us", "our", "ours", "you", "your", "yours",
    "'s",

    # Conjunctions & Basic Prepositions
    "and", "or", "but", "if", "then", "else", "when",
    "as", "at", "by", "for", "in", "of", "on", "to", "with",
    "about", "up", "down", "out", "off", "again", "further",
    "once", "here", "there", "now", "just",

    # Auxiliary & Modal Verbs (raw + lemmatized forms)
    "am", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "having",
    "do", "does", "did", "doing",
    "can", "could", "may", "might", "must", "shall", "should",
    "will", "would",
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