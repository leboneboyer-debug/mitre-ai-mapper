from pathlib import Path

from mitre_ai_mapper.loader import load_attack_data, parse_techniques
from mitre_ai_mapper.search import get_technique, search_techniques


def test_attack_data_integration():
    project_root = Path(__file__).resolve().parents[1]
    data_path = project_root / "data" / "raw" / "enterprise-attack-1.0.json"

    # Load the actual ATT&CK dataset
    data = load_attack_data(data_path)

    # Convert the raw objects into Technique objects
    techniques = parse_techniques(data)

    assert len(techniques) > 0

    # Retrieve a known technique by its ATT&CK ID
    technique = get_technique(techniques, "T1059")

    assert technique is not None

    # Search the dataset using the retrieved technique's name
    results = search_techniques(techniques, technique.name)

    assert any(result.id == "T1059" for result in results)