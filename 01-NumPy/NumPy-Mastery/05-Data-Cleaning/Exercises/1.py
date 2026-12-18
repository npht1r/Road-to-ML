import numpy as np

data = np.array([10, np.nan, 30, 40, np.nan, 60])

mask = np.isnan(data)

print(mask)
print(np.sum(mask))
print(data[~mask])
print(np.nanmean(data))

print(np.where(mask,np.nanmean(data),data))


