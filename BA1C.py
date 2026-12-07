
Pattern = input()

complement = ""

for i in Pattern:
    if i == "A":
        complement += "T"
    elif i == "T":
        complement += "A"
    elif i == "C":
        complement += "G"
    elif i == "G":
        complement += "C"

result = complement[::-1]

print(result)
