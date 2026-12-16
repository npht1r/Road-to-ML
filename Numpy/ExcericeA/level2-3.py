import numpy as np
data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print(data[1,1])
print(data[0,:])
print(data[:,2])
print(data[0:2,:])

print(data[0:2,0:2])