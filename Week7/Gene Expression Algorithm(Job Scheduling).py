import random
print("Name : Parv D Parekh , USN : 1BM24CS198")

JOBS = [4, 2, 7, 5, 3]
MACHINES = 2

fitness = lambda g: max(
    sum(JOBS[i] for i, m in enumerate(g) if m == k) for k in range(MACHINES)
)

pop = [
    [random.randrange(MACHINES) for _ in JOBS] for _ in range(6)
]

for _ in range(20):
    pop.sort(key=fitness)
    p1, p2 = pop[0], pop[1]
    child = p1[:2] + p2[2:]
    child[random.randrange(len(JOBS))] = random.randrange(MACHINES)
    pop[-1] = child

best = min(pop, key=fitness)
print("Best Schedule:", best, "| Makespan:", fitness(best))