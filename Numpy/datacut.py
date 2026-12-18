import numpy as np

rng = np.random.default_rng(42)

data = np.array([
    [80, 90],
    [75, 85],
    [60, 70],
    [95, 90],
    [45, 55],
    [85, 80],
    [70, 75],
    [90, 95],
    [65, 60],
    [88, 92]
])

index = rng.permutation(len(data))

print(index)

train_index = index[:8]
test_index = index[8:]

train_data = data[train_index]
test_data = data[test_index]
