import numpy as np

data = np.array([
    [85,90,75],
    [60,70,80],
    [95,85,90],
    [45,55,65],
    [80,95,85]
    ])

name = np.array(["John","Mike","Sarah","David","Alice"])

print(data.shape, data.ndim , data.size)

for i in range(len(name)):
    print(name[i],data[i,:])
    
print(data)
print(data[:,0])
print(np.mean(data,axis=1))
print(np.mean(data,axis=0))
print("max = ",np.max(data,axis=0)," min = ",np.min(data,axis=0))

avg = np.mean(data,axis=1)

op = avg >= 70

print(name[op])
print(data[op])

data += 5

data = data.astype(np.float32)
weight = np.array([0.4,0.35,0.25])
print(np.dot(data,weight))