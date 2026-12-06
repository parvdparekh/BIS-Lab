import math, random
print("Name : Parv D Parekh , USN : 1BM24CS198")

vehicles = [(1, 2), (10, 3), (5, 12)]
slots = [(2, 3), (8, 2), (4, 10), (11, 5)]

dist = lambda a: sum(
    math.dist(vehicles[v], slots[s]) for v, s in enumerate(a)
)
nests = [random.sample(range(len(slots)), len(vehicles)) for _ in range(10)]

for _ in range(50):
  egg = random.sample(range(len(slots)), len(vehicles))
  j = random.randrange(10)
  if dist(egg) < dist(nests[j]):
    nests[j] = egg
  nests.sort(key=dist)
  nests[-2:] = [
      random.sample(range(len(slots)), len(vehicles)) for _ in range(2)
  ]

best = min(nests, key=dist)
for v, s in enumerate(best):
  print(f"Vehicle {v+1}-> Slot {s+1}")
print(f"Distance={dist(best):.2f}")