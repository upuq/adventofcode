number = {}
with open("day1.txt", "r", encoding="UTF-8") as f:
    text = f.read()
    t_split = text.split()

for num in t_split:
    if num not in number:
        number[num] = 0
    number[num] += 1

res1 = min(number.values())
key1 = next((k for k, v in number.items() if v == res1))
print(key1)

del number[key1]

res2 = min(number.values())
key2 = next((k for k, v in number.items() if v == res2))
print(key2)

del number[key2]

res3 = min(number.values())
key3 = next((k for k, v in number.items() if v == res3))
print(key3)

del number[key3]

print(f"Result: {int(key1) * int(key2) * int(key3)}")