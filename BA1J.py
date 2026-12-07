
def hamming_distance(p, q):
    count = 0

    for i in range(len(p)):
        if p[i] != q[i]:
            count += 1

    return count


def neighbors(pattern, d):

    if d == 0:
        return {pattern}

    if len(pattern) == 1:
        return {'A', 'C', 'G', 'T'}

    neighborhood = set()
    suffix = pattern[1:]

    for text in neighbors(suffix, d):

        if hamming_distance(suffix, text) < d:
            for nucleotide in "ACGT":
                neighborhood.add(nucleotide + text)
        else:
            neighborhood.add(pattern[0] + text)

    return neighborhood


def reverse_complement(pattern):

    complement = {
        'A': 'T',
        'T': 'A',
        'C': 'G',
        'G': 'C'
    }

    return ''.join(complement[c] for c in pattern[::-1])


text, k, d = input().split()

k = int(k)
d = int(d)

count = {}

for i in range(len(text) - k + 1):

    pattern = text[i:i + k]

    for neighbor in neighbors(pattern, d):

        count[neighbor] = count.get(neighbor, 0) + 1

        rc = reverse_complement(neighbor)

        count[rc] = count.get(rc, 0) + 1


maximum = max(count.values())

result = []

for pattern in count:
    if count[pattern] == maximum:
        result.append(pattern)

print(*sorted(result))
