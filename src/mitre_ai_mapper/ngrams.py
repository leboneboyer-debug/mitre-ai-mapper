from mitre_ai_mapper.helpers import remove_stopwords, normalize_cybersecurity_terms

# Generates overlapping character n-grams of length n from normalized text.
def generate_ngrams(text: str, n: int = 3) -> list[str]:

    text = text.lower().strip()

    if len(text) < n:
        return []

    return [text[i : i + n] for i in range(len(text) - n + 1)]


# Computes average best-match character Jaccard similarity from query terms to document terms.
def calculate_ngram_similarity(query: str, document: str) -> float:

    if not query:
        return 0.0

    query_words = normalize_cybersecurity_terms(query)
    document_words = normalize_cybersecurity_terms(document)

    best_scores = []

    for query_word in query_words:
        best_similarity = 0.0

        for word in document_words:
            query_grams = set(generate_ngrams(query_word))
            text_grams = set(generate_ngrams(word))

            union = query_grams | text_grams
            overlap = query_grams & text_grams

            similarity = len(overlap) / len(union) if union else 0.0

            if best_similarity < similarity:
                best_similarity = similarity

        best_scores.append(best_similarity)

    return sum(best_scores) / len(best_scores) if best_scores else 0.0