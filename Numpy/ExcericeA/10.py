import numpy as np
X = np.random.rand(5, 784)

W = np.random.rand(784, 128)

b = np.random.rand(128)

print(X.shape,W.shape)
z = X@W 
z += b
print(z.shape)
print(z)