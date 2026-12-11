with open("day11.txt", "r", encoding="UTF-8") as f:
    lines = [l for l in f.read().splitlines() if l.strip()]

acc = 2026
BIG = 10**30

def parse(line: str):
    t = line.split()
    if t[2] == "acc":
        kind, X = "add", int(t[4])
    else:
        kind, X = "sub", int(t[2])
    cond = None
    if "if" in t:
        cond = (t[-2], int(t[-1]))
    return kind, X, cond

program = [parse(l) for l in lines]

def add(acc: int, number: int):
    return acc + number

def subtract(acc: int, number: int):
    return number - acc

def cut(S, lo, hi):
    res = []
    for (a, b) in S:
        a2 = max(a, lo)
        b2 = min(b, hi)
        if a2 <= b2:
            res.append((a2, b2))
    return res

def tidy(S):
    S = sorted(S)
    out = []
    for a, b in S:
        if out and out[-1][1] + 1 >= a:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out

def backwards(S, cmd):
    kind, X, cond = cmd
    if kind == "add":
        before = [(a - X, b - X) for (a, b) in S]
    else:
        before = [(X - b, X - a) for (a, b) in S]

    if cond is None:
        return before

    op, Y = cond
    if op == "<":
        yes, no = (-BIG, Y - 1), (Y, BIG)
    else:
        yes, no = (Y + 1, BIG), (-BIG, Y)

    part_a = cut(before, *yes)
    part_b = cut(S, *no)
    return part_a + part_b

S = [(2026, 2026)]

for cmd in reversed(program):
    S = tidy(backwards(S, cmd))

print(sum(b - a + 1 for a, b in S))


# Part 1
# for inst in instructions:
#     if len(inst) >= 7:
#         if "<" == inst[7]:
#             if acc < int(inst[8]):
#                 if "+" == inst[3]:
#                     acc = add(acc, int(inst[4]))
#                 elif "-" == inst[3]:
#                     acc = subtract(acc, int(inst[2]))

#         elif ">" == inst[7]:
#             if acc > int(inst[8]):
#                 if "+" == inst[3]:
#                     acc = add(acc, int(inst[4]))
#                 elif "-" == inst[3]:
#                     acc = subtract(acc, int(inst[2]))

#     elif "+" == inst[3]:
#         acc = add(acc, int(inst[4]))
#     elif "-" == inst[3]:
#         acc = subtract(acc, int(inst[2]))



print()