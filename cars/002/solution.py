import re

with open(0, "r") as f:
    plates = [line.strip() for line in f.readlines()[1:]]

pattern = r"([A-Z]{2}-\d{2}-\d{2})|(\d{2}-[A-Z]{2}-\d{2})|(\d{2}-\d{2}-[A-Z]{2})|([A-Z]{2}-\d{2}-[A-Z]{2})"

print(sum((0 if re.fullmatch(pattern, p) else 1) for p in plates))
