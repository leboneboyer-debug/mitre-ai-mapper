import json
import re
from dataclasses import replace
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


# Removes citation markers, HTML code tags and markdown link URLs from ATT&CK descriptions.
def clean_description(text: str) -> str:
    text = re.sub(r"\(Citation:[^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\(https?://[^)]*\)", r"\1", text)
    text = re.sub(r"</?code>", "", text)
    return re.sub(r"[ \t]{2,}", " ", text).strip()


# Maps each technique's STIX id to the data components that detect it.
# ATT&CK v18+ records this as detection strategy -> analytic -> data component
# instead of the old x_mitre_data_sources field.
def build_data_component_map(objects: list[dict]) -> dict[str, list[str]]:
    by_id = {obj["id"]: obj for obj in objects if "id" in obj}
    components: dict[str, set[str]] = {}

    for obj in objects:
        if obj.get("type") != "relationship" or obj.get("relationship_type") != "detects":
            continue

        strategy = by_id.get(obj.get("source_ref"), {})

        for analytic_ref in strategy.get("x_mitre_analytic_refs", []):
            analytic = by_id.get(analytic_ref, {})

            for source in analytic.get("x_mitre_log_source_references", []):
                component = by_id.get(source.get("x_mitre_data_component_ref"), {})

                if "name" in component:
                    components.setdefault(obj["target_ref"], set()).add(component["name"])

    return {key: sorted(names) for key, names in components.items()}


# Maps each technique's STIX id to its procedure examples: the descriptions on
# "uses" relationships from groups, software and campaigns.
def build_procedure_map(objects: list[dict]) -> dict[str, list[str]]:
    procedures: dict[str, list[str]] = {}

    for obj in objects:
        if obj.get("type") != "relationship" or obj.get("relationship_type") != "uses":
            continue

        if obj.get("revoked") or obj.get("x_mitre_deprecated"):
            continue

        target = obj.get("target_ref", "")
        text = clean_description(obj.get("description", ""))

        if target.startswith("attack-pattern--") and text:
            procedures.setdefault(target, []).append(text)

    return procedures


# Builds a Technique object from a MITRE ATT&CK dictionary, or returns None if required fields are missing.
def parse_technique(obj: dict) -> Technique | None:
    reference = get_attack_reference(obj)

    if reference is None:
        return None

    technique_id = reference.get("external_id")
    name = obj.get("name")
    description = clean_description(obj.get("description", ""))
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


# Parses all current "attack-pattern" objects (techniques and sub-techniques) into Technique instances.
# Revoked and deprecated objects are skipped. Sub-techniques are named "Parent: Child",
# because names such as "DLL" or "Windows Service" are ambiguous on their own.
def parse_techniques(data: dict) -> list[Technique]:
    objects = data["objects"]
    data_components = build_data_component_map(objects)
    procedures = build_procedure_map(objects)
    techniques = []

    for obj in objects:
        if obj.get("type") != "attack-pattern":
            continue

        if obj.get("revoked") or obj.get("x_mitre_deprecated"):
            continue

        technique = parse_technique(obj)

        if technique is None:
            continue

        components = data_components.get(obj.get("id"))

        if components:
            technique = replace(technique, data_sources=components)

        technique = replace(technique, procedures=procedures.get(obj.get("id"), []))

        techniques.append(technique)

    names = {technique.id: technique.name for technique in techniques}

    for index, technique in enumerate(techniques):
        parent_id, _, sub_id = technique.id.partition(".")

        if sub_id and parent_id in names:
            techniques[index] = replace(technique, name=f"{names[parent_id]}: {technique.name}")

    return techniques
