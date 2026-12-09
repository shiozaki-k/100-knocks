!pip install -U ginza ja-ginza

import spacy
nlp = spacy.load('ja_ginza')

text = '''
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
'''
doc = nlp(text)

for t in doc:
    print(t.i, t.text, t.lemma_, t.pos_, t.tag_, t.dep_, t.head.text, sep='\t')

for t in doc:
    if t.pos_ == "VERB":
        print("t.text")