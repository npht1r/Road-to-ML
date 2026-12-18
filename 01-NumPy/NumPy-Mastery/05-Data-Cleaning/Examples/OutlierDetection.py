import numpy as np

data = np.array([10, 12, 13, 14, 15, 16, 18, 100])

q1 = np.percentile(data,25)
q3 = np.percentile(data,75)

iqr = q3 - q1

lower = q1 - (1.5 * iqr)
upper = q3 + (1.5 * iqr)

print(lower,upper)

mask = (data < lower) | (data > upper)

print(data[mask])
print(data[~mask])

data = np.array([-10, 30, 50, 90, 120])
print(np.clip(data, 0, 100))