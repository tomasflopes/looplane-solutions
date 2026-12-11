import re

pattern = r"(?P<where>[HA])(?P<score>\d-\d)"
results = []

with open(0, "r") as f:
    for token in f.readlines()[1].split():
        match = re.fullmatch(pattern, token)
        results.append(match.groupdict())

goals_away = 0
diff = 0

for res in results:
    gh, ga = list(map(int, res["score"].split("-")))
    if res["where"] == "A":
        goals_away += ga
        gh, ga = ga, gh

    diff += gh - ga

print(diff, goals_away)
