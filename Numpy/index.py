import numpy as np

data = np.array([1,2,3,4,5,6,7,8,9,10])
data *= 10
print(data)

print(data[2])

print(data[-1],data[-2])

print(data[0:5:1])
print(data[:5])
print(data[:5:2])


students = np.array([
    [20, 170, 65],
    [21, 165, 55],
    [19, 180, 75]
])

data = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

print(students[2,2])

print(students[1])

print(students[:,1])

print(data[0:2, 0:2])

print(data[:,:2])
print(data[1:, :])