import numpy as np

data = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(data.flatten())
print(data.reshape(-1,data.size))