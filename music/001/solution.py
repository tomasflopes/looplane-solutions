with open(0, "r") as f:
    s = sum([int(line.strip()) for line in f.readlines()[1].split()])

print(f"{s//3600}:{s%3600//60}:{s%3600%60}")
