"""Map every ATT&CK 1.0 technique ID to its counterpart in a newer release.

Usage: python scripts/build_id_mapping.py OLD_BUNDLE.json NEW_BUNDLE.json OUTPUT.csv

Statuses:
  unchanged   same ID and name
  renamed     same ID, new name
  revoked     MITRE replaced it (followed through "revoked-by" relationships)
  deprecated  no official replacement; choose new_id by hand
"""
import csv
import json
import re
import sys

FIELDS = ["old_id", "old_name", "status", "new_id", "new_name", "mitre_suggestions"]


def load(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)["objects"]


def attack_id(obj):
    for reference in obj.get("external_references", []):
        if reference.get("source_name") == "mitre-attack":
            return reference.get("external_id")
    return None


def build_mapping(old_objects, new_objects):
    by_stix_id = {o["id"]: o for o in new_objects}
    patterns = {attack_id(o): o for o in new_objects if o["type"] == "attack-pattern"}
    revoked_by = {
        o["source_ref"]: o["target_ref"]
        for o in new_objects
        if o["type"] == "relationship" and o["relationship_type"] == "revoked-by"
    }

    def full_name(obj):
        parent_id, _, sub_id = attack_id(obj).partition(".")
        if sub_id:
            return f"{patterns[parent_id]['name']}: {obj['name']}"
        return obj["name"]

    rows = []

    for old in old_objects:
        if old["type"] != "attack-pattern":
            continue

        old_id = attack_id(old)
        new = patterns[old_id]
        seen = set()

        while new.get("revoked") and new["id"] in revoked_by and new["id"] not in seen:
            seen.add(new["id"])
            new = by_stix_id[revoked_by[new["id"]]]

        row = dict.fromkeys(FIELDS, "")
        row.update(old_id=old_id, old_name=old["name"])

        if new.get("x_mitre_deprecated") or new.get("revoked"):
            # Text before the first blank line is MITRE's deprecation notice.
            notice = new.get("description", "").split("\n\n")[0]
            suggested = re.findall(r"techniques/(T\d{4})(?:/(\d{3}))?", notice)
            row.update(
                status="deprecated",
                mitre_suggestions=" ".join(f"{a}.{b}" if b else a for a, b in suggested),
            )
        else:
            if attack_id(new) != old_id:
                status = "revoked"
            elif new["name"] != old["name"]:
                status = "renamed"
            else:
                status = "unchanged"
            row.update(status=status, new_id=attack_id(new), new_name=full_name(new))

        rows.append(row)

    return sorted(rows, key=lambda row: row["old_id"])


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)

    old_path, new_path, output = sys.argv[1:]
    rows = build_mapping(load(old_path), load(new_path))

    with open(output, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {output}")


if __name__ == "__main__":
    main()
