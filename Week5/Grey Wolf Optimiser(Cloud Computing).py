import random
print("Name : Parv D Parekh , USN : 1BM24CS198")

cost_matrix = [
    [10, 5, 7],
    [20, 10, 14],
    [15, 7, 10],
    [30, 15, 20],
    [25, 12, 17]
]

num_tasks, num_vms = 5, 3
wolves = [[random.randint(0, num_vms - 1) for _ in range(num_tasks)] for _ in range(10)]

def get_makespan(wolf):
    vm_times = [0] * num_vms
    for task_idx, vm_idx in enumerate(wolf):
        vm_times[vm_idx] += cost_matrix[task_idx][vm_idx]
    return max(vm_times)

for _ in range(20):
    wolves.sort(key=get_makespan)
    
    alpha = wolves[0]
    beta  = wolves[1]
    delta = wolves[2]
    
    for i in range(3, len(wolves)):
        for j in range(num_tasks):
            wolves[i][j] = random.choice([alpha[j], beta[j], delta[j]])

best_schedule = wolves[0]
print("Best Assignment (Task -> VM):", best_schedule)
print("Minimum Makespan:", get_makespan(best_schedule), "seconds")