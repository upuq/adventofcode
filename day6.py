from collections import defaultdict

with open("day6.txt", "r", encoding="UTF-8") as f:
    instructions = f.read()
instructions = instructions.split()

dic_of_all = defaultdict(set)

for inst in instructions:
    a, rest = inst.split("-")
    a = int(a)
    if "," in rest:
        b = rest.split(",")
        for bs in b:
            bs = int(bs)
            dic_of_all[bs].add(a)
            dic_of_all[a].add(bs)
    else:
        b = int(rest)
        dic_of_all[b].add(a)
        dic_of_all[a].add(b)

def distance(start, neighbours):
    dist = {start: 0}
    todo = [start]

    while len(todo) != 0:
        light = todo[0]
        del todo[0]
        for n in neighbours[light]:
            if n not in dist:
                dist[n] = dist[light] + 1
                todo.append(n)
    return dist

corners = [corner for corner in dic_of_all if len(dic_of_all[corner]) == 2]
print(len(corners))
print(len(dic_of_all))
dist_list = []

# for corner in corners:
    
#     dist_list.append(distance(corner, dic_of_all))

#     for light in dic_of_all:
#         d1, d2, d3, d4 = [distance(corner, dic_of_all) for corner in corners]
#         if d1[light] == d2[light] and d2[light] == d3[light] and d3[light] == d4[light]:
#             print(corner)
#             break
n = 41
A = corners[0]
dA = distance(A, dic_of_all)

B = [corner for corner in corners if dA[corner] == n - 1][0]
dB = distance(B, dic_of_all)

pos = {}
for light in dic_of_all:
    r = (dA[light]+dB[light]+n-1)//2
    c = dA[light] - r
    pos[light] = (r, c)

def umrechnen(r, c, tausch, sx, sy):
    if tausch:
        u = c
        v = r
    else:
        u = r
        v = c
    return (sx * u, sy * v)

ziel = { 1: (47, 30), 2: (29, 59), 3: (56, 35) }

for tausch in [True, False]:
    for sx in [1, -1]:
        for sy in [1, -1]:
            (x1, y1) = umrechnen(*(pos[1]), tausch, sx, sy)
            dx = ziel[1][0] - x1
            dy = ziel[1][1] - y1

            alleTrue = True
            for id in [2, 3]:
                (x, y) = umrechnen(*pos[id], tausch, sx, sy)
                if (x + dx, y + dy) != ziel[id]:
                    alleTrue = False
            if alleTrue:
                (x, y) =umrechnen(*pos[2026], tausch, sx, sy)
                print(f"{x + dx}, {y +dy}")






    