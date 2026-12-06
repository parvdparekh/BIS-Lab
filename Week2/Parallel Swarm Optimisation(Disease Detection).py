import random
import math
print("Name : Parv D Parekh , USN : 1BM24CS198")

D = 30
dataset = [([random.random() for _ in range(D)], i % 2) for i in range(60)]
train_data, test_data = dataset[:42], dataset[42:]

def evaluate_accuracy(selected_indices):
    correct = 0
    for test_x, test_y in test_data:
        best_dist, pred_y = float('inf'), 0
        for train_x, train_y in train_data:
            dist = sum((test_x[d] - train_x[d]) ** 2 for d in selected_indices)
            if dist < best_dist:
                best_dist, pred_y = dist, train_y
        if pred_y == test_y:
            correct += 1
    return correct / len(test_data)

def fitness(position):
    selected = [d for d in range(D) if position[d] == 1]
    k = len(selected)
    if k == 0:
        return 0.0
    acc = evaluate_accuracy(selected)
    penalty = 0.001 * (k / D)
    return acc - penalty

N, MAX_ITER = 20, 30
pos = [[random.randint(0, 1) for _ in range(D)] for _ in range(N)]
vel = [[random.uniform(-1, 1) for _ in range(D)] for _ in range(N)]
pBest_pos = [p[:] for p in pos]
pBest_score = [-1.0] * N
gBest_pos, gBest_score = [0] * D, -1.0

print("Starting optimization")
for i in range(1, MAX_ITER + 1):
    for j in range(N):
        score = fitness(pos[j])
        if score > pBest_score[j]:
            pBest_score[j], pBest_pos[j] = score, pos[j][:]
        if score > gBest_score:
            gBest_score, gBest_pos = score, pos[j][:]

    for j in range(N):
        for d in range(D):
            r1, r2 = random.random(), random.random()
            vel[j][d] = (0.7 * vel[j][d] + 
                         1.5 * r1 * (pBest_pos[j][d] - pos[j][d]) + 
                         1.5 * r2 * (gBest_pos[d] - pos[j][d]))
            s = 1 / (1 + math.exp(-vel[j][d]))
            pos[j][d] = 1 if random.random() < s else 0

    print(f"{i}-Best fitness = {gBest_score:.4f}")

opt_indices = [d for d in range(D) if gBest_pos[d] == 1]
final_acc = evaluate_accuracy(opt_indices) * 100

print("Optimization Complete")
print(f"Selected {len(opt_indices)} out of {D} features")
print(f"Optimal feature indices: {opt_indices}")
print(f"Final classification Accuracy: {final_acc:.2f}%")