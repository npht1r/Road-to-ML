import numpy as np

data1 = np.array([1, 2, 3, 4, 5, 6])

res = data1.reshape(2,3)
print(res)

data2 = np.arange(1, 13)

print(data2.reshape(3, 4))

print(data2.reshape(4,-1))
