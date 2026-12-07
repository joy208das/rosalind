
pattern, text, d = input().split()
d = int(d)

positions = []

for i in range(len(text) - len(pattern) + 1):

    substring = text[i:i + len(pattern)]

    count = 0

    for j in range(len(pattern)):
        if pattern[j] != substring[j]:
            count += 1

    if count <= d:
        positions.append(i)

print(*positions)
