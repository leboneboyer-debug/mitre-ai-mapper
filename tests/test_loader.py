import pytest
import json

from mitre_ai_mapper.loader import (
    load_attack_data,
    get_attack_reference,
    parse_technique,
    parse_techniques,
)

# Test Suite for load_attack_data
# ===================================


def test_load_attack_data(tmp_path):
    sample_data = {"objects": []}

    file_path = tmp_path / "sample.json"

    with open(file_path, "w") as file:
        json.dump(sample_data, file)

    result = load_attack_data(file_path)

    assert result == sample_data


def test_nonextistent_attack_data(tmp_path):
    file_path = tmp_path / "unknown.json"

    with pytest.raises(FileNotFoundError):
        load_attack_data(file_path)


# Test Suite for get_attack_reference()
# ===================================


def test_get_attack_reference():
    sample_object = {
        "external_references": [
            {"source_name": "other-source", "external_id": "ABC123"},
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            },
        ]
    }

    result = get_attack_reference(sample_object)

    assert result["external_id"] == "T1059"
    assert result["source_name"] == "mitre-attack"


def test_no_attack_reference():
    sample_object = {
        "external_references": [
            {"source_name": "other-source", "external_id": "ABC123"},
            {
                "source_name": "new-source",
                "external_id": "T9999",
                "url": "https://attack.mitre.org/techniques/T99/",
            },
        ]
    }

    result = get_attack_reference(sample_object)

    assert result is None


# Test Suite for parse_technique()
# ===================================


def test_parse_technique():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "kill_chain_phases": [
            {
                "kill_chain_name": "mitre-attack",
                "phase_name": "scripting-attack"
            }
        ],
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
        "x_mitre_data_sources": [
                "Windows Registry",
                "File monitoring",
                "Process monitoring"
        ],
        "x_mitre_platforms":[
            "Windows"
        ]

    }

    result = parse_technique(sample_object)

    assert result.id == "T1059"
    assert result.name == "Command and Scripting Interpreter"
    assert (
        result.description == "Adversaries may abuse command and script interpreters."
    )
    assert result.url == "https://attack.mitre.org/techniques/T1059/"

    assert result.tactics == ["Scripting Attack"]
    assert result.platforms == ["Windows"]
    assert result.data_sources == [
        "Windows Registry",
        "File monitoring",
        "Process monitoring"]


def test_parse_no_technique():
    empty_obj = {}
    result = parse_technique(empty_obj)

    assert result is None


def test_parse_technique_no_id():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "external_references": [
            {
                "source_name": "mitre-attack",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
    }

    result = parse_technique(sample_object)
    assert result is None


def test_parse_technique_no_name():
    sample_object = {
        "description": "Adversaries may abuse command and script interpreters.",
        "external_references": [
            {
                "external_id": "T1059",
                "source_name": "mitre-attack",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
    }

    result = parse_technique(sample_object)
    assert result is None


def test_parse_technique_no_description():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
    }

    result = parse_technique(sample_object)

    assert result is not None
    assert result.description == ""


def test_parse_technique_no_url():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "external_references": [
            {"source_name": "mitre-attack", "external_id": "T1059"}
        ],
    }

    result = parse_technique(sample_object)

    assert result is not None
    assert result.url == ""

def test_parse_technique_no_tactics():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
        "x_mitre_data_sources": [
                "Windows Registry",
                "File monitoring",
                "Process monitoring"
        ],
        "x_mitre_platforms":[
            "Windows"
        ]

    }

    result = parse_technique(sample_object)

    assert result is not None
    assert result.tactics == []

def test_parse_technique_no_data_sources():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "kill_chain_phases": [
            {
                "kill_chain_name": "mitre-attack",
                "phase_name": "scripting-attack"
            }
        ],
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ],
        "x_mitre_platforms":[
            "Windows"
        ]

    }

    result = parse_technique(sample_object)

    assert result is not None
    assert result.data_sources == []

def test_parse_technique_no_platforms():
    sample_object = {
        "name": "Command and Scripting Interpreter",
        "description": "Adversaries may abuse command and script interpreters.",
        "kill_chain_phases": [
            {
                "kill_chain_name": "mitre-attack",
                "phase_name": "scripting-attack"
            }
        ],
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": "T1059",
                "url": "https://attack.mitre.org/techniques/T1059/",
            }
        ]
    }

    result = parse_technique(sample_object)

    assert result is not None
    assert result.platforms == []




# Test Suite for parse_techniques()
# ===================================


def test_parse_techniques():
    sample_data = {
        "objects": [
            {
                "type": "attack-pattern",
                "name": "Command and Scripting Interpreter",
                "description": "Adversaries may abuse command and script interpreters.",
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "T1059",
                        "url": "https://attack.mitre.org/techniques/T1059/",
                    }
                ],
            },
            {
                "type": "attack-pattern",
                "name": "Account Discovery",
                "description": "Adversaries may discover accounts.",
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "T1087",
                        "url": "https://attack.mitre.org/techniques/T1087/",
                    }
                ],
            },
        ]
    }

    results = parse_techniques(sample_data)

    assert len(results) == 2
    assert results[0].id == "T1059"
    assert results[1].id == "T1087"


def test_parse_techniques_ignores_other_types():
    sample_data = {
        "objects": [
            {"type": "malware", "name": "Example Malware"},
            {"type": "tool", "name": "Example Tool"},
        ]
    }

    results = parse_techniques(sample_data)

    assert results == []


def test_parse_techniques_skips_invalid_objects():
    sample_data = {
        "objects": [
            {
                "type": "attack-pattern",
                "name": "Invalid Technique",
                "external_references": [],
            },
            {
                "type": "attack-pattern",
                "name": "Command and Scripting Interpreter",
                "description": "Adversaries may abuse command interpreters.",
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "T1059",
                        "url": "https://attack.mitre.org/techniques/T1059/",
                    }
                ],
            },
        ]
    }

    results = parse_techniques(sample_data)

    assert len(results) == 1
    assert results[0].id == "T1059"


# Test Suite for ATT&CK v18+ parsing
# ===================================


def attack_pattern(stix_id, technique_id, name, **extra):
    return {
        "type": "attack-pattern",
        "id": stix_id,
        "name": name,
        "external_references": [{"source_name": "mitre-attack", "external_id": technique_id}],
        **extra,
    }


def test_parse_techniques_skips_revoked_and_deprecated():
    data = {"objects": [
        attack_pattern("a", "T1003", "OS Credential Dumping"),
        attack_pattern("b", "T1075", "Pass the Hash", revoked=True),
        attack_pattern("c", "T1064", "Scripting", x_mitre_deprecated=True),
    ]}

    assert [t.id for t in parse_techniques(data)] == ["T1003"]


def test_parse_techniques_prefixes_parent_name():
    data = {"objects": [
        attack_pattern("b", "T1003.001", "LSASS Memory"),
        attack_pattern("a", "T1003", "OS Credential Dumping"),
    ]}

    assert parse_techniques(data)[0].name == "OS Credential Dumping: LSASS Memory"


def test_parse_techniques_reads_data_components():
    data = {"objects": [
        attack_pattern("a", "T1003", "OS Credential Dumping"),
        {"type": "relationship", "id": "r", "relationship_type": "detects", "source_ref": "s", "target_ref": "a"},
        {"type": "x-mitre-detection-strategy", "id": "s", "x_mitre_analytic_refs": ["n"]},
        {"type": "x-mitre-analytic", "id": "n",
         "x_mitre_log_source_references": [{"x_mitre_data_component_ref": "d"}]},
        {"type": "x-mitre-data-component", "id": "d", "name": "Process Access"},
    ]}

    assert parse_techniques(data)[0].data_sources == ["Process Access"]


def test_description_is_cleaned():
    obj = attack_pattern(
        "a", "T1003", "OS Credential Dumping",
        description="Use [LSASS](https://attack.mitre.org/x) via <code>procdump</code>.(Citation: Example)",
    )

    assert parse_technique(obj).description == "Use LSASS via procdump."


def test_parse_techniques_reads_procedure_examples():
    data = {"objects": [
        attack_pattern("attack-pattern--a", "T1003", "OS Credential Dumping"),
        {"type": "relationship", "id": "r1", "relationship_type": "uses",
         "source_ref": "malware--m", "target_ref": "attack-pattern--a",
         "description": "[Example](https://attack.mitre.org/x) dumps credentials.(Citation: Report)"},
        {"type": "relationship", "id": "r2", "relationship_type": "uses", "revoked": True,
         "source_ref": "malware--m", "target_ref": "attack-pattern--a", "description": "Old."},
    ]}

    assert parse_techniques(data)[0].procedures == ["Example dumps credentials."]
