import re

with open(0, "r") as f:
    classifications = f.readlines()[1].split()

PATTERN = r'(?:(?P<pos>\d+)(?P<fast>F?)|(?P<dnf>DNF))'

points = {
  1: 25,
  2: 18,
  3: 15,
  4: 12,
  5: 10,
  6: 8,
  7: 6,
  8: 4,
  9: 2,
  10: 1
}

total = 0
for c in classifications:
  g = re.fullmatch(PATTERN, c)
  if g:
    p = g.group('pos')
    if p != None and int(p) <= 10:
      total += points[int(p)]
      if g.group('fast') == "F":
        total += 1

print(total)
