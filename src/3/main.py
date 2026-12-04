import numpy as np

grid = np.genfromtxt("input.txt", delimiter=1, dtype=str, comments=None) == "#"  # type: ignore

print(grid)

squares = 0
n = len(grid)

for y in range(n):
    for x in range(n):
        max_size = n - max(x, y)
        for s in range(1, max_size):
            for k in range(s):
                if (
                    grid[x, y + k]
                    and grid[x + k, y + s]
                    and grid[x + s, y + s - k]
                    and grid[x + s - k, y]
                ):
                    squares += 1

print(squares)
