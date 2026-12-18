def to_minutes(t):
    h, m = map(int, t.split(":"))
    return h * 60 + m

with open(0, "r") as f:
    C = int(f.readline())
    num_buses = int(f.readline())
    bus_times = list(map(to_minutes, f.readline().split()))
    num_passengers = int(f.readline())
    passenger_times = list(map(to_minutes, f.readline().split()))

i = 0
total_wait = 0

for bus in bus_times:
    seats = C
    while i < num_passengers and passenger_times[i] <= bus and seats > 0:
        total_wait += bus - passenger_times[i]
        i += 1
        seats -= 1

print(f"{total_wait} {num_passengers - i}")
