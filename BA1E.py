
genome, k, L, t = input().split()

k = int(k)
L = int(L)
t = int(t)

clumps = set()

for i in range(len(genome) - L + 1):

    window = genome[i:i + L]

    count = {}

    for j in range(L - k + 1):

        pattern = window[j:j + k]

        count[pattern] = count.get(pattern, 0) + 1

        if count[pattern] >= t:
            clumps.add(pattern)

print(*clumps)
