#==国名==
#==== 自転車競技 ====

import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:  #gzipファイルを読む
    for line in f:                                                      #１記事ごとに
        d = json.loads(line)                                            #１行の文字列を辞書にする
        if d["title"] == "イギリス":                                     
            s = d["text"]   #内容を抜き出す

for line in s.split("\n"):  #内容は１行なので，改行文字で区切ったリストにし，１行ずつlineとして抜き出す．
    for level, section in re.findall(r'^(={2,})\s*(.+?)\s*={2,}$', line):   #\sは空白
        print(section, len(level) - 1)  #secionはセクション名，levelは=の数