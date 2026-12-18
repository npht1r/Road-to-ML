import numpy as np

rng = np.random.default_rng(42)

data = np.array([10, 20, 30, 40, 50, 60])

print(rng.choice(data,3))
print(rng.choice(data,4,replace=False))
print(rng.choice(data,10,replace=True))
print(rng.choice(
    data,
    20,
    p=[0.1,0.1,0.2,0.2,0.2,0.2]))