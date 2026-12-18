import numpy as np

data = np.array([10, 20, np.nan, 40, np.nan])

print(data)
print(np.isnan(data))

mask = ~np.isnan(data)

print(data[mask])

print(np.sum(np.isnan(data)))