with open(0, "r") as f:
    lines = [line.strip() for line in f.readlines()]
    teams = lines[1].split()
    matches = lines[3:]

p = {team: {"goals": 0, "diff": 0, "points": 0} for team in teams}

for m in matches:
    a, result, b = m.split()
    ag, bg = map(int, result.split("-"))
    p[a]["goals"] += ag
    p[b]["goals"] += bg
    p[a]["diff"] += ag - bg
    p[b]["diff"] += bg - ag
    if ag > bg:
        p[a]["points"] += 3
    elif bg > ag:
        p[b]["points"] += 3
    else:
        p[a]["points"] += 1
        p[b]["points"] += 1

standings = sorted(
    p.items(),
    key=lambda item: (-item[1]["points"], -item[1]["diff"], -item[1]["goals"], item[0]),
)

print(standings[0][0], standings[-1][0])
