import spacy

nlp = spacy.load("en_core_web_sm")

text = "dumping credentials while modifying access tokens with .bashrc."

doc = nlp(text)

for token in doc:
    print(
        f"Token: {token.text:15} "
        f"Lemma: {token.lemma_:12} "
        f"POS: {token.pos_:8} "
        f"Tag: {token.tag_:8} "
        f"Morph: {token.morph}"
    )