from nltk.stem import PorterStemmer
from mitre_ai_mapper.tfidf import tokenize

stemmer = PorterStemmer()

examples = [
    "discover discovery",
    "dump dumping dumped",
    "credential credentials",
    "access accessing accessed",
    "privilege privileges",
]

for example in examples:
    tokens = tokenize(example)
    stems = [stemmer.stem(token) for token in tokens]

    print(f"\nOriginal: {example}")
    print(f"Lemmas:   {tokens}")
    print(f"Stems:    {stems}")

