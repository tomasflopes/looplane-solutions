with open(0, "r") as f:
    data = [
        (i + 1, list(map(float, line.split())))
        for i, line in enumerate(f.readlines()[1:])
    ]

print(min(data, key=lambda row: (row[1][1], row[1][0], row[0]))[0])
