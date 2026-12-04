with open("day4.txt", "r", encoding="UTF-8") as f:
    text = f.read()

text = text.replace("\n", "")

counter = 0


for p in range(1, len(text)+1):
    for r in range(p):
        gruppe = text[r::p]
        bekannt = set(gruppe) - {"?"}
        if len(bekannt) > 1:
            break
    else:
        counter += p
        break

print(counter)