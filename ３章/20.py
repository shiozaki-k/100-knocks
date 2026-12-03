import gzip
import json

with gzip.open("jawiki-country.json.gz", "rt", encoding="utf-8") as f:  #gzipファイルを読む
    for line in f:                                                      #１記事ごとに
        d = json.loads(line)                                            #１行の文字列を辞書にする
        if d["title"] == "イギリス":                                     
            print(d["text"])