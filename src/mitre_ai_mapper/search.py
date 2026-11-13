from mitre_ai_mapper.models import Technique

from mitre_ai_mapper.tfidf import (
    calculate_inverse_document_frequency,
    calculate_relevance_score,
    calculate_cosine_similarity
)



def get_technique(
    techniques: list[Technique], 
    technique_id: str
) -> Technique | None:
    for technique in techniques:
        if technique.id == technique_id:
            return technique
    return None

def search_techniques(
    techniques: list[Technique],
    query: str
) -> list[Technique]:

    documents = [
    f"{technique.name} {technique.description}"
    for technique in techniques
    ]

    idf_scores = calculate_inverse_document_frequency(documents)

    scored_techniques = []

    for technique, document in zip(techniques, documents):
        score = calculate_relevance_score(document, query, idf_scores)
        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [
        technique
        for technique, score in scored_techniques
        if score > 0
    ]

def search_techniques_cosine(
    techniques: list[Technique],
    query: str
) -> list[Technique]:

    documents = [
    f"{technique.name} {technique.description}"
    for technique in techniques
    ]

    idf_scores = calculate_inverse_document_frequency(documents)

    scored_techniques = []

    for technique, document in zip(techniques, documents):
        score = calculate_cosine_similarity(document, query, idf_scores)
        scored_techniques.append((technique, score))

    scored_techniques.sort(key=lambda item: item[1], reverse=True)

    return [
        technique
        for technique, score in scored_techniques
        if score > 0
    ]









