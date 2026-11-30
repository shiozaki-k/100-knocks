with open("popular-names.txt", encoding="utf-8") as f:
    lines = f.readlines()

count = {}

for line in lines:
    head = line.split("\t")[0]
    if head in count:
        count[head] += 1 
    else:
        count[head] = 1

result = sorted(count.items(), key=lambda x: x[1], reverse=True)

for name, c in result:
    print(c, name)