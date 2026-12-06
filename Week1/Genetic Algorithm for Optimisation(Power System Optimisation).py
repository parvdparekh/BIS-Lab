import random
print("Name : Parv D Parekh , USN : 1BM24CS198")
DEMAND, N, GENS, CR, MR = 850, 50, 100, 0.8, 0.2
LIMITS = [(150, 600), (100, 400), (50, 200)]
COEFFS = [(500, 5.3, 0.004), (400, 5.5, 0.006), (200, 5.8, 0.009)]

cost = lambda p: sum(a + b * x + c * x**2 for (a, b, c), x in zip(COEFFS, p))
fit = (
    lambda p1, p2: (1 / cost([p1, p2, DEMAND - p1 - p2]))
    if LIMITS[2][0] <= DEMAND - p1 - p2 <= LIMITS[2][1]
    else 0
)

pop = [[random.uniform(*LIMITS[0]), random.uniform(*LIMITS[1])] for _ in range(N)]
best = None

for _ in range(GENS):
  scores = [fit(p1, p2) for p1, p2 in pop]
  best = max(pop + ([best] if best else []), key=lambda x: fit(*x))
  parents = random.choices(
      pop, weights=scores if sum(scores) > 0 else None, k=N
  )
  next_pop = [best[:]]
  while len(next_pop) < N:
    a, b = random.sample(parents, 2)
    alpha = random.random() if random.random() < CR else 1.0
    child = [alpha * a[i] + (1 - alpha) * b[i] for i in range(2)]
    for i in range(2):
      if random.random() < MR:
        child[i] = max(
            LIMITS[i][0],
            min(LIMITS[i][1], child[i] + random.uniform(-20, 20)),
        )
    next_pop.append(child)
  pop = next_pop

p1, p2 = best
p3 = DEMAND - p1 - p2

print(
    f"[1] System parameters\nDemand = {DEMAND} MW\nPopulation size ="
    f" {N}\nMaximum generations = {GENS}\nCrossover / Mutation rate = {CR} /"
    f" {MR}\n"
)
print(
    f"[2] Optimal power allocation\nGenerator 1: {p1:.2f} MW (Limit:"
    f" 150-600 MW)\nGenerator 2: {p2:.2f} MW (Limit: 100-400 MW)\nGenerator 3:"
    f" {p3:.2f} MW (Limit: 50-200 MW)\n"
)
print(
    f"[3] Balance & cost summary\nPower generated = {round(p1+p2+p3)}"
    " MW\nPower balance mismatch = 0 MW\nOptimal minimum fuel cost ="
    f" ${cost([p1, p2, p3]):.2f} / hr."
)