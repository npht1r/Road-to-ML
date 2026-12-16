import numpy as np

data = np.array([10, 20, 30, 40, 50])

data[:2] = 0
print(data)

data = np.array([10, 20, 30, 40, 50])

data[data > 30] = 999

print(data)