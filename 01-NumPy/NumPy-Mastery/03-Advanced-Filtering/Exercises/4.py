import numpy as np 

data = np.array([
    [80, 90, 75],
    [60, 70, 80],
    [95, 85, 90],
    [45, 55, 65],
    [85, 95, 80]
])

print(data[np.all(data>=70,axis=1)])
print(data[np.any(data<50,axis=1)])

print(data[np.mean(data,axis=1)>=80])
print(data[(np.mean(data,axis=1)>=80) & ~np.any(data<50,axis=1)])