import numpy as np

rng1 = np.random.default_rng(42)
rng2 = np.random.default_rng(42)

print(rng1.integers(1,101,10),rng1.random(5))
print(rng2.integers(1,101,10),rng2.random(5))

