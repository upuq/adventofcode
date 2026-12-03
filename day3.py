with open("day3.txt", "r", encoding="UTF-8") as f:
    text = f.read()
    
text = text.splitlines()

counter = 0

for i, line in enumerate(text):
    for j, char in enumerate(line):
        line_length = len(line)

        if char == "#":
            for size in range(1, len(line)):
                if j+size < line_length and i+size < line_length:
                    if (
                        line[j+size] == "#"
                        and text[i+size][j] == "#"
                        and text[i+size][j+size] == "#"
                    ):
                        counter += 1
                else:
                    continue

            for dr in range(1, line_length):
                for dc in range(1, line_length):
                    v = (dr, dc)
                    w = (dc, -dr)
                    c1 = (i+v[0], j+v[1])
                    c2 = (i+v[0]+w[0], j+v[1]+w[1])
                    c3 = (i+w[0], j+w[1])

                    if (
                        (0 <= c1[0] < line_length and 0 <= c1[1] < line_length)
                        and (0 <= c2[0] < line_length and 0 <= c2[1] < line_length)
                        and (0 <= c3[0] < line_length and 0 <= c3[1] < line_length)
                    ):
                        if (
                            text[c1[0]][c1[1]] == "#"
                            and text[c2[0]][c2[1]] == "#"
                            and text[c3[0]][c3[1]] == "#"
                        ):
                            counter += 1


print(counter)