import numpy as np

scores = np.array([75, 30, 95, 60, 85, 45])

data = np.array([
    [80, 40, 90],
    [60, 95, 70],
    [85, 55, 75]
])

print(np.sort(scores))
print(np.sort(scores)[::-1])

print(np.sort(data))