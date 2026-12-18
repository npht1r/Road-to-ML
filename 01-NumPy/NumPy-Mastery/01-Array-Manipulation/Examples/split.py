import numpy as np

data = np.array([1, 2, 3, 4, 5, 6])

result = np.split(data, 3)

print(result)


data = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

res = np.split(data,2,axis=0)
print(res)

res = np.split(data,2,axis=1)
print(res)