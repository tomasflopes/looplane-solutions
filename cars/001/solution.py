with open(0, "r") as f:
    lines = [line.strip() for line in f.readlines()]
    l = lines[0]
    speeds = lines[2].split()

print(sum(1 if s > l else 0 for s in speeds))
