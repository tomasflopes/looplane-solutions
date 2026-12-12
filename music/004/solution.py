with open(0, "r") as f:
    data = f.read().split()

plays = list(map(int, data[2:]))
last_seen = {}
left = repeats = longest = 0

for right, song in enumerate(plays):
    if song in last_seen:
        repeats += 1
        left = max(left, last_seen[song] + 1)

    last_seen[song] = right
    longest = max(longest, right - left + 1)

print(repeats, longest)
