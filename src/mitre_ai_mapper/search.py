from mitre_ai_mapper.models import Technique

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

    query = query.lower()
    matches = []

    for technique in techniques:
        if query in technique.name.lower() or query in technique.description.lower():
            matches.append(technique)
    return matches



