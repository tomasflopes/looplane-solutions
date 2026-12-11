with open(0, "r") as f:
    form = f.readline().strip().replace("-", "")

WINDOW = 10

windows = (form[i : i + WINDOW] for i in range(len(form) - WINDOW + 1))
scores = [3 * w.count("W") + w.count("D") for w in windows]
best, worst = max(scores), min(scores)

print(best, worst)
