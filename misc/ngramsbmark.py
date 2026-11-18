from mitre_ai_mapper.ngrams import generate_ngrams

query = "discover"

technique_names = [
    "Account Discovery",
    "Bypass User Account Control"
]

names = technique_names[0].lower().split() + technique_names[1].lower().split()

query_ngrams = set(generate_ngrams(query))

for name in names:
    name_ngrams = set(generate_ngrams(name))
    print(name_ngrams)
    overlap = query_ngrams & name_ngrams
    union = query_ngrams | name_ngrams

    similarity = len(overlap) / len(union) if union else 0.0

    print(f"{name}: {similarity:.4f}")