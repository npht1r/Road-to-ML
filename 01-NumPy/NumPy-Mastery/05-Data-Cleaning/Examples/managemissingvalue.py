import numpy as np

data = np.array([
    [80, 90, 75],
    [60, np.nan, 80],
    [95, 85, 90],
    [45, 55, np.nan]
])

mask = ~np.any(np.isnan(data),axis=1)

print(data[mask])

data = np.array([10, 20, np.nan, 40, 50])
print(np.nanmean(data))

#data[np.isnan(data)] = np.nanmean(data)
#print(data)

data = np.array([
    [80, 90, np.nan],
    [60, np.nan, 80],
    [95, 85, 90],
    [45, 55, 65]
])

mean = np.nanmean(data,axis=0)
mask = np.isnan(data)

clean_data = np.where(mask,mean,data)



print(mask)
print(clean_data)

