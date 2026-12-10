import os
os.makedirs('outputs', exist_ok=True)  # すでにあってもエラーにならない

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

with open('outputs/30.txt', 'w', encoding='utf-8') as f:
    for t in doc:
        if t.pos_ == "VERB":    #品詞が動詞だったら                
          print(t.text,  file=f)     #表層系（そのまま）を出力