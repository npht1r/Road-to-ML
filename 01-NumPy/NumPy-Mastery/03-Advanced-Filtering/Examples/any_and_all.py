import numpy as np

scores = np.array([45, 80, 65, 90, 35, 75, 100])

x = np.any(scores > 70)

y = np.all(scores > 70)

print(x,y)

data = np.array([
    [80, 90, 75],
    [60, 70, 80],
    [95, 85, 90],
    [45, 55, 65]
])

print(np.any(data >= 90))
print(np.all(data >= 50))

print(np.any(data >= 90,axis=1))
print(np.all(data >= 50,axis=1))

data = np.array([
    [80, 90, 75],
    [60, 70, 80],
    [95, 85, 90],
    [45, 55, 65],
    [85, 95, 80]
])

mask = np.all(data >= 70, axis=1)
print(data[mask])

mask = np.any(data < 50, axis=1)
print(data[mask],"\n")

avg = np.mean(data, axis=1)
mask = (avg >= 80) & np.all(data >= 50, axis=1)
print(data[mask])