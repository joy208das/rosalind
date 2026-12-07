
genome = input()

skew = [0]

for char in genome:
    if char == 'G':
        skew.append(skew[-1] + 1)

    elif char == 'C':
        skew.append(skew[-1] - 1)

    else:
        skew.append(skew[-1])

minimum = min(skew)

positions = []

for i in range(len(skew)):
    if skew[i] == minimum:
        positions.append(i)

print(*positions)
