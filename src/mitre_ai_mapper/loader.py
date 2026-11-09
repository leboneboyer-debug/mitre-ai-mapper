import json
from pathlib import Path

from mitre_ai_mapper.models import Technique


def load_attack_data(path: str | Path) -> dict:
    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

def get_attack_reference(obj: dict) -> dict | None:
    for reference in obj.get("external_references", []):
        if reference.get("source_name") == "mitre-attack":
            return reference
    return None

def parse_technique(obj: dict) -> Technique | None:
    reference = get_attack_reference(obj)

    if reference is None:
        return None

    technique_id = reference.get("external_id")
    name = obj.get("name")
    description = obj.get("description", "")
    url = reference.get("url", "")

    if technique_id is None or name is None:
        return None

    return Technique(technique_id, name, description, url)  

def parse_techniques(data: dict) -> list[Technique]:
    techniques = []

    for obj in data["objects"]:
        if obj.get("type") != "attack-pattern":
            continue

        technique = parse_technique(obj)

        if technique is not None:
            techniques.append(technique)
    
    return techniques

    

