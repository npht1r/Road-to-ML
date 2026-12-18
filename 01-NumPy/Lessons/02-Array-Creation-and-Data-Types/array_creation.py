import numpy as np

data1 = np.zeros(5)

data2 = np.zeros((5,5))

data3 = np.ones(5)
data4 = np.ones((5,5))

data5 = np.full(3,7)
data6 = np.full((5,5),7)

data7 = np.arange(1,10)
data8 = np.linspace(0,100,5)

data9 = np.array([1,2,3,4,5] , dtype = np.float32)
data10 = data9.astype(np.float64)

print(data1)
print(data2)
print(data3)
print(data4)
print(data5)
print(data6)
print(data7)
print(data8)
print(data9)
print(data10)