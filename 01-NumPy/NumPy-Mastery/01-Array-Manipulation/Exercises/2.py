import numpy as np
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])

x = np.stack((a,b),axis=0)
print(x.shape)

y = np.stack((a,b),axis=1)
print(y.shape)