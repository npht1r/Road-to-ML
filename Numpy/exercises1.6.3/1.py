import numpy as np

data = np.array([10, 20, 30, 40, 50])

print(np.any(data > 40))
print(np.all(data > 5))
print(np.any(data == 100))
print(np.all(data < 60))