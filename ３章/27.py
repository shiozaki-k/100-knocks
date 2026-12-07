#|確立形態1 = [[イングランド王国]]／[[スコットランド王国]]<br />（両国とも[[合同法 (1707年)|1707年合同法]]まで）

import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
            d = json.loads(line)
            if d["title"] == "イギリス":
                s = d["text"]

m = re.search(r"^\{\{基礎情報.*?$(.*?)^\}\}$", s, re.MULTILINE | re.DOTALL)      #"{{基礎情報~~~~~\n"から"}}\n"までの中身
body = m.group(1)

info={}
for key, value in re.findall(r"^\|(.*?)\s*=\s*(.*?)(?=\n\||\Z)", body, re.MULTILINE | re.DOTALL):
    info[key] = value.strip()       #末尾の改行をstrip()で取り除く

for key in info:
    info[key] = re.sub(r"'{2,5}", "", info[key])

for key in info:
    info[key] = re.sub(r"\[\[(?!ファイル:|Category:)(?:[^|\]]*\|)?(.*?)\]\]", r"\1", info[key])        #(?:[^|\]]*\|)?は記事名|表示名だった時の記事名|の処理
    #[[ファイル:~~~~|]], [[Category:~~~~|]]を消さないように

for key, value in info.items():
    print(key, ":", value)