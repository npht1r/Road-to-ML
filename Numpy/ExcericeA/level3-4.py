import numpy as np
scores = np.array([45, 80, 65, 90, 35, 75, 100])

print(scores[scores> 70])
print(scores[scores< 60])
print(scores[(scores >= 60) & (scores<=90)])

scores[scores < 50] = 50
print(scores)