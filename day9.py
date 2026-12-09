with open("day9.txt", "r", encoding="UTF-8") as f:
    mainboard = f.read()

mainboard = mainboard.split()


times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

SHAPES = {
    "|": {"top", "bottom"},
    "-": {"left", "right"},
    "F": {"bottom", "right"},
    "7": {"bottom", "left"},
    "L": {"top", "right"},
    "J": {"top", "left"},
}
OPPOSITE = {"top": "bottom", "bottom": "top", "left": "right", "right": "left"}
OFFSET = {"top": (0, -1), "bottom": (0, 1), "left": (-1, 0), "right": (1, 0)}

# pos: dict[tuple[int, int], list[str]] = {}

# for y, line in enumerate(mainboard):
#     for x, char in enumerate(line):
#         if char == ".":
#             pos[(x, y)] = ["|", "-", "F", "7", "L", "J"]
#         elif char == "|":
#             pos[(x, y)] = [char]
#         elif char == "-":
#             pos[(x, y)] = [char]
#         elif char == "F":
#             pos[(x, y)] = [char]
#         elif char == "7":
#             pos[(x, y)] = [char]
#         elif char == "L":
#             pos[(x, y)] = [char]
#         elif char == "J":
#             pos[(x, y)] = [char]

# changed = True

# while changed:
#     changed = False
#     for p in pos:
#         new = []
#         for form in pos[p]:
#             ok = True
#             for r in ["top", "bottom", "left", "right"]:
#                 neigbour = (p[0] + OFFSET[r][0], p[1] + OFFSET[r][1])

#                 connection = r in SHAPES[form]

#                 if neigbour not in pos: 
#                     if connection:
#                         ok = False
#                 elif len(pos[neigbour]) == 1:
#                     neigbourShape = next(iter(pos[neigbour]))
#                     neigbourConnection = OPPOSITE[r] in SHAPES[neigbourShape]
#                     if connection != neigbourConnection:
#                         ok = False

#             if ok:
#                 new.append(form)
#         if new != pos[p]:
#             pos[p] = new
#             changed = True

# total = 0
# for p in pos:
#     if len(pos[p]) == 1:
#         shape = next(iter(pos[p]))
#         total += times[shape] * (1 + p[1] + 1000 * p[0])

# print(f"Part 1:{total}")


# Part 2:

cells = set()
for y, line in enumerate(mainboard):
    for x, char in enumerate(line):
        if char != "#":
            cells.add((x, y))
N = len(cells)

edges = {}
cell_edges = {p: [] for p in cells}

def schluessel(p, q):
    return tuple(sorted((p, q)))

def setze(k, value):
    if edges[k] == value:
        return False
    if edges[k] != "unbekannt":
        raise ValueError("Fehler, fixe ihn twin")
    edges[k] = value
    return True

def cell_rule(p):
    ks = cell_edges[p]
    yes = len([k for k in ks if edges[k] == "ja"])
    unknown = [k for k in ks if edges[k] == "unbekannt"]
    if yes == 2:
        value = "nein"
    elif yes + len(unknown) == 2:
        value = "ja"
    else:
        value = None
    if not value:
        return False
    res = [setze(k, value) for k in unknown]
    return any(res)

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def connect(a, b):
    ra = find(a)
    rb = find(b)
    if ra != rb:
        parent[ra] = rb
        size[rb] += size[ra]

def circle_rule():
    global parent, size
    parent = {cell: cell for cell in cells}
    size = {cell: 1 for cell in cells}
    ja_edges = [k for k in edges if edges[k] == "ja"]
    for k in ja_edges:
        connect(k[0], k[1])
    
    candidates = [
        k for k in edges if edges[k] == "unbekannt"
        and find(k[0]) == find(k[1])
        and size[find(k[0])] < N
        ] 
    res = [setze(k, "nein") for k in candidates]
    return any(res)

for p in cells:
    for r in ["top", "bottom", "left", "right"]:
        q = (p[0] + OFFSET[r][0], p[1] + OFFSET[r][1])
        if q in cells:
            key = schluessel(p ,q)
            edges[key] = "unbekannt"
            cell_edges[p].append(key)

for p in cells:
    if mainboard[p[1]][p[0]] != ".":
        z = mainboard[p[1]][p[0]]
    else:
        continue
    for r in ["top", "bottom", "left", "right"]:
        q = (p[0] + OFFSET[r][0], p[1] + OFFSET[r][1])
        if q in cells:
            setze(schluessel(p, q), "ja" if r in SHAPES[z] else "nein")


print(len(edges)) 

changed = True
while changed:
    changed = False

    for p in cells:
        changed = cell_rule(p) or changed
    

    if not changed:
        changed = circle_rule()
print(len(edges))       

def richtungen_von(p):
    result = set()
    for r in ["top", "bottom", "left", "right"]:
        q = (p[0] + OFFSET[r][0], p[1] + OFFSET[r][1])
        if q in cells and edges[schluessel(p, q)] == "ja":
            result.add(r)
    return result 
 
total = 0

for p in cells:
    richtungen = richtungen_von(p)
    form = next(f for f in SHAPES if SHAPES[f] == richtungen)
    total += times[form] * (1 + p[1] + 1000 * p[0])

print(f"Part 2: {total}")




