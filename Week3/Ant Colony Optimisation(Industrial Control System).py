import numpy as np
print("Name : Parv D Parekh , USN : 1BM24CS198")

def get_itae(kp, ki, kd):
    y, dy, integral, itae, dt = 0.0, 0.0, 0.0, 0.0, 0.05
    for t in np.arange(0, 10, dt):
        err = 1.0 - y
        integral += err * dt
        u = kp * err + ki * integral - kd * dy
        dy += (u - 3 * dy - 2 * y) * dt
        y += dy * dt
        itae += t * abs(err) * dt
    return itae if abs(y) < 10 else 1e6

nodes = [np.linspace(0.1, 10, 40), np.linspace(0.1, 25, 40), np.linspace(0.1, 5, 40)]
tau = np.ones((3, 40))
eta = np.ones((3, 40))
alpha, beta, rho, Q = 1.0, 2.0, 0.5, 10.0
best_gains, best_itae = None, float('inf')

for _ in range(30):
    for _ in range(20):
        path = []
        for p in range(3):
            prob = (tau[p] ** alpha) * (eta[p] ** beta)
            j = np.random.choice(40, p=prob / prob.sum())
            path.append(j)
        
        gains = [nodes[p][path[p]] for p in range(3)]
        cost = get_itae(*gains)
        
        if cost < best_itae:
            best_gains, best_itae = gains, cost
            
        for p in range(3):
            tau[p][path[p]] += Q / cost
            eta[p][path[p]] = 1.0 / cost

    tau *= (1 - rho)

print("Optimal Gains (Kp, Ki, Kd):", [float(round(g, 2)) for g in best_gains])
print("ITAE:", round(best_itae, 4))