from mitre_ai_mapper.loader import (
    load_attack_data,
    parse_techniques
)

from collections import Counter


data = load_attack_data("data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

for technique in techniques[:5]:
    print(technique.name)
    print("Tactics:", technique.tactics)
    print("Platforms:", technique.platforms)
    print("Data Sources:", technique.data_sources)
    print()