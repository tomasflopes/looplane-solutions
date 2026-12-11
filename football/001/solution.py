from collections import Counter

with open(0, "r") as f:
    n = Counter(f.readline().strip())

print(n["W"] * 3 + n["D"] * 1 + n["L"] * 0)
