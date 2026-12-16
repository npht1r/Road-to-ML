import numpy as np 

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = np.stack((a,b),axis=0)
print(c)

c = np.stack((a,b),axis=1)
print(c)


a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6]
])

result = np.vstack((a, b))

print(result)

a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5],
    [6]
])

result = np.hstack((a, b))

print(result)
c = np.concatenate((a,b),axis=1)
print(c)

