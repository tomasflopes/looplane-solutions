with open(0, "r") as f:
    a, b = [line.strip() for line in f.readlines()]

print(sum(1 if x == y else 0 for x, y in zip(a, b)))
