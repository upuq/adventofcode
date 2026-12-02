distance = 0
last_step: str = "r"

pattern = ["r", "o", "y", "g", "b", "v"]

with open("day2.txt", "r", encoding="UTF-8") as f:
    instruction = f.read()

instruction = list(instruction)

instruction.sort(key=["r", "v", "b", "g", "y", "o"].index)

for inst in instruction:

    idx_inst = pattern.index(inst)
    idx_last_step = pattern.index(last_step)
    res = (idx_inst - idx_last_step) % 6
    if res == 0:
        distance += 6
    else:
        distance += res
    last_step = inst

print(distance)
