import math


seed = "hrcqnwdf"
password_start = 1454
password_length = 16

number = 100000000000000

new_start = number + password_start

anwser_part_1 = "hfdwnrcnqcdwnqhf"

counter = 1
# while len(seed) <= new_start + password_length - 1:
#     snipet = seed[counter-1:counter+counter-1]
#     seed += snipet[::-1]
#     counter += 1

def buchstabe_an(p: int):
    while p > len(seed):
        t = p - len(seed)
        N = (-1 + math.isqrt(1 + 8 * t)) // 2
        if N * (N+1)/2 < t:
            N = N + 1
        j = t - (N-1)*N//2
        p = 2*N - j
    return seed[p - 1]

password = ""
for i in range(0, password_length):
    password += buchstabe_an(new_start + i)


print(password)
