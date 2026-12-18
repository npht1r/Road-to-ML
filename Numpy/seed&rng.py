import numpy as np

np.random.seed(12)
print(np.random.rand(10))

rng1 = np.random.default_rng(42)
rng2 = np.random.default_rng(41)
rng3 = np.random.default_rng(40)

print(rng1.integers(1,100,10))
print(rng2.integers(1,100,10))
print(rng3.integers(1,100,10))