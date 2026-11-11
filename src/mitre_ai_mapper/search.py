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

    queries = query.lower().split()
    name_matches = []
    description_matches = []
    cross_field_matches = []

    if not queries:
        return []

    for technique in techniques:
        combined_text = technique.name + " " + technique.description

        if all(query in technique.name.lower() for query in queries):
            name_matches.append(technique)
            
        elif all(query in combined_text.lower() for query in queries):
            cross_field_matches.append(technique)

        elif all(query in technique.description.lower() for query in queries):
            description_matches.append(technique)


    return name_matches + cross_field_matches + description_matches



