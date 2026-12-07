
def FrequentWords(Text, k):
    freq = {}

    for i in range(len(Text) - k + 1):
        pattern = Text[i:i+k]

        if pattern not in freq:
            freq[pattern] = 1
        else:
            freq[pattern] += 1

    max_count = max(freq.values())

    result = []

    for pattern in freq:
        if freq[pattern] == max_count:
            result.append(pattern)

    return result


Text, k = input().split()
k = int(k)

print(*FrequentWords(Text, k))
