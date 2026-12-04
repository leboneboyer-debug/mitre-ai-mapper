import spacy
from mitre_ai_mapper.tfidf import tokenize

nlp = spacy.load("en_core_web_sm")


def custom_spacy_tokenizer(text: str) -> list[str]:
    doc = nlp(text.lower())
    tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct and not token.is_space:
            tokens.append(token.lemma_)

    for chunk in doc.noun_chunks:
        clean_chunk = [t.lemma_ for t in chunk if not t.is_stop and not t.is_punct]
        if len(clean_chunk) > 1:
            tokens.append("_".join(clean_chunk))

    for token in doc:
        if token.dep_ == "dobj" and token.head.pos_ == "VERB":
            verb = token.head.lemma_
            obj = token.lemma_
            tokens.append(f"{verb}_{obj}")
            tokens.append(f"{obj}_{verb}")

    return tokens


# Test comparison
print(tokenize("collect documents and other files stored on the infected machine"))
# Output: ['account', 'discovery', 'account_discovery']
