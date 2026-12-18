import numpy as np

data = np.array([10, 20, 10, 30, 20, 40, 10])

result = np.unique(data)
print(result)

value , count = np.unique(data,return_counts=True)

print(value)
print(count)

