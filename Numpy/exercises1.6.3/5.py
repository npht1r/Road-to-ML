import numpy as np

names = np.array([
    "John",
    "Mike",
    "Sarah",
    "David",
    "Alice",
    "Bob"
])

data = np.array([
    [85, 90, 80],
    [60, 75, 65],
    [95, 95, 90],
    [45, 55, 60],
    [80, 85, 90],
    [70, 65, 75]
])

mask = (np.mean(data,axis=1) >= 75) & (np.all(data>=50,axis=1)) & (np.any(data >= 90,axis=1))

print(names[mask])
print(data[mask])
print(np.mean(data[mask],axis=1))
