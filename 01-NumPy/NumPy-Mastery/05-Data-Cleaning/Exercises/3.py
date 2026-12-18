import numpy as np

data = np.array([
    [80, 90, 75],
    [np.nan, 70, 80],
    [95, 85, np.nan],
    [45, 55, 65],
    [80, np.nan, 90]
])

count = np.sum(np.isnan(data),axis=0)
print(count)

mask = ~np.any(np.isnan(data),axis=1)
print(data[mask])

mean = np.nanmean(data,axis=0)
print(mean)

mask = np.isnan(data)

new_data = np.where(mask,mean,data)

print(new_data)