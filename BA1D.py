
pattern, genome = input().split()

positions = []

for i in range(len(genome)):
    if genome[i:i + len(pattern)] == pattern:
        positions.append(i)

print(*positions)
