import numpy as np

data = np.array([
    [80, 90, 75],
    [60, 70, 80],
    [95, 85, 90],
    [45, 55, 65]
])

print(np.any(data >= 90,axis=1))
print(np.all(data >= 50,axis=1))
print(np.all(data[:,0] >= 50))  