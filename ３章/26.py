#確立形態4 : 現在の国号「'''グレートブリテン及び北アイルランド連合王国'''」に変更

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
    info[key] = re.sub(r"'{2,5}", "", value)

for key, value in info.items():
    print(key, ":", value)