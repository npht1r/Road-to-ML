import numpy as np

data = np.array([10, 20, 30, 40, 50])
result1 = np.random.choice(data, size=4)
result2 = np.random.choice(data, size=4, replace=False)

print(result1)
print(result2)

data = np.array([10, 20, 30])

result = np.random.choice(
    data,
    size=10,
    p=[0.7, 0.2, 0.1]
)

print(result)