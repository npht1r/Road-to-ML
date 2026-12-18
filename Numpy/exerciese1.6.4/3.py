import numpy as np

rng = np.random.default_rng(42)

data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

rng.shuffle(data)

print(data)

new_data = rng.permutation(data)

print(data)
print(new_data)