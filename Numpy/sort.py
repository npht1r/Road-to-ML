import numpy as np

import numpy as np

scores = np.array([80, 45, 90, 60, 75, 30])

s = np.sort(scores)
r = np.sort(scores)[::-1]
print(s)
print(r)

data = np.array([
    [5, 4, 10],
    [1, 9, 6],
    [3, 5, 7]
])

print(np.sort(data,axis=None))
print(np.sort(data,axis=0))
print(np.sort(data,axis=1))
