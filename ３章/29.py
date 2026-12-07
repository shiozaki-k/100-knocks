import gzip
import json
import re
import requests

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:
    for line in f:
            d = json.loads(line)
            if d["title"] == "イギリス":
                s = d["text"]

m = re.search(r"^\{\{基礎情報.*?$(.*?)^\}\}$", s, re.MULTILINE | re.DOTALL)      #"{{基礎情報~~~~~\n"から"}}\n"までの中身
body = m.group(1)

info={}
for key, value in re.findall(r"^\|(.*?)\s*=\s*(.*?)(?=\n\||\Z)", body, re.MULTILINE | re.DOTALL):
    if key == "国旗画像":
        params = {
        "action": "query",
        "titles": "File:" + value.strip(),      #ページ名
        "prop": "imageinfo",        #画像について
        "iiprop": "url",        #ページ内に関して，urlを受け取る
        "format": "json",       #Json形式で返させる
        }
    
        headers = {"User-Agent": "nlp100-study/0.1 (personal study)"}
        r = requests.get("https://ja.wikipedia.org/w/api.php", params=params, headers=headers)
        data = r.json()         #{"query": {"pages": {"ページ番号": {"title": "File:...", "imageinfo": [{"url": "https://..."}]}}}}

        for page in data["query"]["pages"].values():
            print(page["imageinfo"][0]["url"])