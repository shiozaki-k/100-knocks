#[[ファイル:Lenepveu, Jeanne d'Arc au siège d'Orléans.jpg|thumb|left|[[ジャンヌ・ダルク]]]]

import gzip
import json
import re

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
        d = json.loads(line)
        if d["title"] == "イギリス":
            s = d["text"]

for line in s.split("\n"):
    names = re.findall(r"\[\[ファイル:(.+?)(?:\||\]\])", line)
    for name in names:
        print(name)