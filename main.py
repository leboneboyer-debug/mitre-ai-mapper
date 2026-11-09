from mitre_ai_mapper.loader import (
    load_attack_data,
    parse_techniques
)

from mitre_ai_mapper.search import (
    get_technique,
    search_techniques
)

data = load_attack_data("data/raw/enterprise-attack-1.0.json")
techniques = parse_techniques(data)

print("Parsed Techniques:", len(techniques))

for technique in techniques[:5]:
    print(technique.name, technique.id)

print("-" * 30)

result = get_technique(techniques, "T1145")

if result is not None:
    print(f"Found technique: {result.name}")
else:
    print("Technique not found")

result2 = search_techniques(techniques, "access")

if result2:
    for technique in result2:
        print("-" * 88)
        print(f"ID: {technique.id}")
        print(f"Name: {technique.name}")
        print(f"Description: {technique.description}")
        print(f"URL: {technique.url}" )
else:
    print("Techniques Not Found")

print(data.keys())
print(len(data["objects"]))
