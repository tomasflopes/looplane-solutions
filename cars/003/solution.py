with open(0, "r") as f:
    values = list(map(int, f.read().split()))

l, r = values[0], values[1]
station_count = values[2]
stations = sorted(values[3 : 3 + station_count])

position = 0
stops = 0

while position + r < l:
    reachable = position + r
    next_position = position

    for station in stations:
        if station > reachable:
            break
        if station > next_position:
            next_position = station

    if next_position == position:
        print(-1)
        break

    position = next_position
    stops += 1
else:
    print(stops)
