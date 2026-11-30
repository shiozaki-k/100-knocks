with open("popular-names.txt", encoding="utf-8") as f:
    lines = f.readlines()

lines.sort(key=lambda line: int(line.split("\t")[2]), reverse=True)

for line in lines:
    print(line, end="")