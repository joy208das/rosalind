
p, q = input().split()

count = 0

for i in range(len(p)):
    if p[i] != q[i]:
        count += 1

print(count)
