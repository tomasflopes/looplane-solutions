with open(0, "r") as f:
    times = f.readlines()[1].split()

print(min(times))
