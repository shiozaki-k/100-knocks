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
    info[key] = re.sub(r"'{2,5}", "", info[key])        #斜体と太字

for key in info:
    info[key] = re.sub(r"\[\[(?!ファイル:|Category:)(?:[^|\]]*\|)?(.*?)\]\]", r"\1", info[key])        #(?:[^|\]]*\|)?は記事名|表示名だった時の記事名|の処理
    info[key] = re.sub(r"\[\[Category:(.*?)\]\]", r"\1", info[key])
    info[key] = re.sub(r"\[\[ファイル:(.*?)\]\]", r"\1", info[key])
    info[key] = re.sub(r"#REDIRECT", "", info[key])
    info[key] = re.sub(r"~~~~", "", info[key])
    info[key] = re.sub(r"<!--\s*(.*?)\s*-->", r"\1", info[key])
    info[key] = re.sub(r"^={2,}\s*(.*?)\s*={2,}", r"\1", info[key], flags=re.MULTILINE)      # == aaa ==
    info[key] = re.sub(r"^[*#;:]+", "", info[key], flags=re.MULTILINE)       # (*, #, :, :) の繰り返しを削除
    info[key] = re.sub(r"----", "", info[key])

for key, value in info.items():
    print(key, ":", value)