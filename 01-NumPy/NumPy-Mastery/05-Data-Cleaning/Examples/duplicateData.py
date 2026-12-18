import numpy as np

data = np.array([10, 20, 10, 30, 20])

print(np.unique(data))

data = np.array([
    [20, 170],
    [21, 175],
    [20, 170],
    [22, 180]
])

print(np.unique(data,axis=0))