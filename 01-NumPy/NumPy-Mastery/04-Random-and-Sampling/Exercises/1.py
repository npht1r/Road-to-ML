import numpy as np

rng = np.random.default_rng(42)

print(rng.random(5))
print(rng.integers(1,101,10))
print(rng.integers(0,51,size=(3,4)))
print(rng.random((5,5)))