from collections import Counter
import re

with open(0, "r") as f:
    data = re.sub(r"[!?;:\",\.]", "", f.readline().lower()).split()

freq = Counter(data)
print(sum(1 for n in freq.values() if n == 1), len(freq.keys()))
