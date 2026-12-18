import numpy as np

data = np.array([10, 20, np.inf, -np.inf, np.nan])

print(np.isinf(data))
print(np.isfinite(data)) 