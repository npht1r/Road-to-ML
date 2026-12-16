import numpy as np

a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6]
])

c = np.vstack((a,b))
d = np.vstack((np.hstack((a[0],b[0])),np.hstack((a[1],b[0]))))

print(c)
print(d)
