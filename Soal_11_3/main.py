import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
], dtype=float)

b = np.array([5, 6], dtype=float)

x = np.linalg.solve(A, b)

print("Solusi =", x)
