import spacy
nlp  = spacy.load("en_core_web_sm")

doc_morph = nlp("Unhappyness occurs when players played while playing")
print("---- Morphological Analysis ---")
for token in doc_morph:
    print(f"Token: {token.text}| Lemma: {token.lemma_}| POS: {token.pos_}| Morph: {token.morph}")

doc_syntax = nlp ("I saw the man with the telescope")
print("---- Syntactic Dependency ---")
for token in doc_syntax:
    print(f"Token: {token.text}| Lemma: {token.lemma_}| POS: {token.pos_}| Morph: {token.morph}| Head: {token.head.text}")

texts = nlp ("She was at the bank")
print("---- MOrphological Analysis and Syntactic Dependency  ----")
for token in texts:
    print(f"Token: {token.text} | Lemma: {token.lemma} | POS: {token.pos_} | Morph: {token.morph} | Head: {token.head.text}")