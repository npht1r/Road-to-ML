import numpy as np

A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print(A + B)
print(A-B)
print(A * B)
print(A @ B) #matrix multiple
print(np.matmul(A,B)) #matrix mutiple

A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

result = np.dot(A, B)

print(result)

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

result = A.T

print(result)
print(result.shape)