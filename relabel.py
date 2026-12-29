import csv, re, pathlib

with open("data/mappings/attack_v1_to_v20.2.csv", encoding="utf-8") as f:
    mapping = {r["old_id"]: r["new_id"] for r in csv.DictReader(f) if r["new_id"]}
mapping["T1064"] = "T1059"  # deprecated, so chosen by hand

for name in ("deval_queries", "test_queries"):
    path = pathlib.Path(f"src/mitre_ai_mapper/queries/{name}.py")
    text = path.read_text(encoding="utf-8")
    text = re.sub(r'("expected": ")(T[\d.]+)(")',
                  lambda m: m[1] + mapping.get(m[2], m[2]) + m[3], text)
    path.write_text(text, encoding="utf-8")