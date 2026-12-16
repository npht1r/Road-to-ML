import numpy as np

data = np.array([10, 20, 10, 30, 20, 40, 10, 50, 30, 20])

value , count =  np.unique(data,return_counts=True)

print(value)

for i in range(len(value)):
    print(np.concatenate((np.array([value[i]]),np.array([count[i]]))))

print(value.size)
