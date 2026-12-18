with open(0, "r") as f:
  lines = f.readlines()
  capacity = int(lines[0])
  stops = [list(map(int, line.strip().split())) for line in lines[2:]]

res = 0
ocupation = 0
for waiting, leaving in stops:
  ocupation -= leaving
  ocupation += waiting
  res += max(0, ocupation-capacity)
  ocupation = min(ocupation, capacity)

print(res)
