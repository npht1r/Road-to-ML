import numpy as np

data = np.array([1, 2, 3, 4, 5])

np.random.shuffle(data)

print(data)


data = np.array([
    [1, 2],
    [3, 4],
    [5, 6],
    [7, 8]
])

np.random.shuffle(data)

print(data)

data = np.array([1, 2, 3, 4, 5])

result = np.random.permutation(data)

print(result)
print(data)

result = np.random.permutation(10)
print(result)