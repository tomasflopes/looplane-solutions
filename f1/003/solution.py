with open(0, "r") as f:
    times = [list(map(int, line.split())) for line in f.readlines()[1:]]

pc = 3
purple = times[0]
pb = sum(times[0])
pbc = 1
for lap in times[1:]:
  l = sum(lap)
  if l < pb:
    pbc += 1
    pb = l

  for i, (t, tp) in enumerate(zip(lap, purple)):
    if t < tp:
      purple[i] = t
      pc += 1

print(pbc, pc)
