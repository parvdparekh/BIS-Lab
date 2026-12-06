import numpy as np
print("Name : Parv D Parekh , USN : 1BM24CS198")

grid = np.array([
    [0, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 0, 0, 0]
], dtype=int)

print("--- Initial Grid (Step 0) ---")
print(grid, "\n")

for step in range(1, 3):
    fire = (grid == 1)
    
    spread = (
        np.pad(fire[1:, :], ((0, 1), (0, 0))) |
        np.pad(fire[:-1, :], ((1, 0), (0, 0))) |
        np.pad(fire[:, 1:], ((0, 0), (0, 1))) |
        np.pad(fire[:, :-1], ((0, 0), (1, 0)))
    )
    
    grid[(grid == 0) & spread] = 1

    print(f"--- Step {step} ---")
    print(grid, "\n")