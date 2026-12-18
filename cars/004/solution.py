from math import ceil

with open(0, "r") as f:
    data = [line.strip().split()[1:] for line in f.readlines()[1:]]

def parse_hours(x):
  hours, minutes = list(map(int, x.split(":")))
  return hours * 60 + minutes

res = 0
FEE_IN_CENTS = 150
MAX_FEE = 1200

for car in data:
  start, end = list(map(parse_hours, car))
  time = end - start

  if time <= 30: continue

  fee = min((ceil(time / 60)) * FEE_IN_CENTS, MAX_FEE)
  res += fee

print(res)
