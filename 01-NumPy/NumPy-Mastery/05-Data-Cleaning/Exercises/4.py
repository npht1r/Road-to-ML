import numpy as np

data = np.array([
    [80, 90, 70],
    [60, 75, 85],
    [80, 90, 70],
    [-10, 110, 95],
    [60, 75, 85]
])

value , count = np.unique(data,axis=0,return_counts=True)

print(value)
print(np.sum(count) - count.size)

clean = np.clip(value,0,100)
print(clean)

mean = np.mean(clean,axis=0)
print(mean)