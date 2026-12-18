import numpy as np
data = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [90, 95, 100],
    [50, 65, 70]
])

print(np.sum(data))
print(np.mean(data))
print(np.max(data))
print(np.min(data))
print(np.mean(data,axis=1))
print(np.mean(data,axis=0))