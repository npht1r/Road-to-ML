import numpy as np

data = np.array([10, np.inf, 20, -np.inf, np.nan, 30, 40])

print(np.isinf(data))
print(np.isnan(data))

mask = np.isfinite(data)

print(data[mask])
print(np.mean(data[mask]))
