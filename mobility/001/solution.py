with open(0, "r") as f:
  print(sum(list(map(int, f.readlines()[1].split()))))
