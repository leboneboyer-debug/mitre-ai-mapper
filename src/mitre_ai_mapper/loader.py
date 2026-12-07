import json
from pathlib import Path

from mitre_ai_mapper.models import Technique

# Loads and parses JSON data from a file path into a dictionary.
def load_attack_data(path: str | Path) -> dict:
    path = Path(path)

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


# Returns the first external reference dictionary from "mitre-attack", or None if absent.
def get_attack_reference(obj: dict) -> dict | None:
    for reference in obj.get("external_references", []):
        if reference.get("source_name") == "mitre-attack":
            return reference
    return None


# Builds a Technique object from a MITRE ATT&CK dictionary, or returns None if required fields are missing.
def parse_technique(obj: dict) -> Technique | None:
    reference = get_attack_reference(obj)

    if reference is None:
        return None

    technique_id = reference.get("external_id")
    name = obj.get("name")
    description = obj.get("description", "")
    url = reference.get("url", "")

    tactics = [
        phase["phase_name"].replace("-", " ").title()
        for phase in obj.get("kill_chain_phases", "")
        if phase.get("kill_chain_name") == "mitre-attack"
    ]


    platforms = obj.get("x_mitre_platforms", [])
    data_sources = obj.get("x_mitre_data_sources", [])

    if technique_id is None or name is None:
        return None

    return Technique(
        technique_id, 
        name, 
        description, 
        url,
        tactics,
        platforms,
        data_sources)


# Extracts and parses all valid "attack-pattern" objects from the loaded dataset into Technique instances.
def parse_techniques(data: dict) -> list[Technique]:
    techniques = []

    for obj in data["objects"]:
        if obj.get("type") != "attack-pattern":
            continue

        technique = parse_technique(obj)

        if technique is not None:
            techniques.append(technique)

    return techniques
