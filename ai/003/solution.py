with open(0, "r") as f:
    lines = [line.strip() for line in f.readlines()]
    p, d = list(map(float, lines[0].split()))
    data = list(map(float, lines[2].split()))

i = 0
m = data[0]
mi = 1
e = len(data)
for idx, b in enumerate(data[1:], start=2):
    if m - b > d:
        i = 0
        m = b
        mi = idx
    else:
        i += 1
    if i >= p:
        e = idx
        break

print(e, mi)
