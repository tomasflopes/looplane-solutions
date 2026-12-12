with open(0, "r") as f:
    values = list(map(int, f.read().split()))
    limit = values[0]

events = longest = run_length = 0

for sample in values[2:]:
    if abs(sample) >= limit:
        if run_length == 0:
            events += 1
        run_length += 1
        longest = max(longest, run_length)
    else:
        run_length = 0

print(events, longest)
