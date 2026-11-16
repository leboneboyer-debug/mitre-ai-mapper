import spacy

nlp = spacy.load("en_core_web_sm")

for text in ["dumping", "credential dumping", "dumped credentials"]:
    doc = nlp(text)

    print(f"\n{text}")
    for token in doc:
        print(token.text, token.pos_, token.lemma_)