import numpy as np

data = np.array([
    45, 48, 50, 52, 55,
    58, 60, 62, 65, 68,
    150, -20
])

sort_data = np.sort(data)

q1 = np.percentile(sort_data,25)
q3 = np.percentile(sort_data,75)

iqr = q3 - q1

lower = q1-(1.5*iqr)
upper = q3+(1.5*iqr)

mask  = (sort_data < lower) | (sort_data > upper)

print(sort_data[mask])

clean_data = sort_data[~mask]
print(clean_data)

print(np.mean(sort_data))
print(np.mean(clean_data))


