with open(0, "r") as f:
  lines = f.readlines()
  k = int(lines[0])
  stints = [list(map(int, line.strip().split())) for line in lines[2].split("P")]

res = min(
    sum(s[i:i+k])
    for s in stints
    for i in range(len(s) - k + 1)
)

print(res)
