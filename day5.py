with open("day5.txt", "r", encoding="UTF-8") as f:
    instructions = f.read()

instructions = instructions.split()

seen = set([0])
todo = [0]

def press(number, button):
    token:str = button.strip("[]")
    if token.isdigit():
        if number == 0:
            new = int(token)
        else:
            new = int(str(number) + token)

    elif token.startswith("*"):
        new = number * int(token[1:])

    elif token.startswith("/"):
        new = number // int(token[1:])

    elif "->" in token:
        repl = token.split("->")
        new = int(str(number).replace(repl[0], repl[1]))

    elif token == "oct":
        new = int(oct(number).removeprefix("0o"))

    elif token == "bksp":
        ziffern = str(number)[:len(str(number))-1]
        if not ziffern:
            new = 0
        else:
            new = int(ziffern)

    if new > 9999:
        return number
    return new

while len(todo) != 0:
    number = todo[0]
    del todo[0]

    for inst in instructions:
        new = press(number, inst)
        if new not in seen:
            todo.append(new)
            seen.add(new)

print(sum(seen))
# all_instructions = []

# instructions1 = instructions
# instructions2 = instructions
# for inst2 in instructions2:
#     for inst1 in instructions1:
#         for inst in instructions:
#             all_instructions.append((inst2, inst1, inst))

# instructions1 = instructions
# for inst1 in instructions1:
#     for inst in instructions:
#         all_instructions.append((inst1, inst))

# for inst in instructions:
#     all_instructions.append((inst,))

# for inst in all_instructions:
#     number = 0
#     for single_inst in inst:
#         if single_inst[1].isdigit() and single_inst[2] != "-":
#             number = int(str(number) + str(single_inst[1]))

#         elif single_inst[1] == "*" and single_inst[2] == "9":
#             number *= 9

#         elif single_inst[1] == "*" and single_inst[2] == "5":
#             number *= 5

#         elif single_inst[1] == "/":
#             number = number//2

#         elif single_inst[1].isdigit() and single_inst[2] == "-":
#             number = int(str(number).replace(single_inst[1], single_inst[4]))

#         elif single_inst[1] == "o":
#             number = int(oct(number).removeprefix("0o"))

#         elif single_inst[1] == "b":
#             if number == 0:
#                 continue
#             else:
#                 try:
#                     number = int(str(number)[:len(str(number))-1])
#                 except ValueError:
#                     number = 0

#     total.add(number)

# print(sum(total))
            
            
                    
        
        



