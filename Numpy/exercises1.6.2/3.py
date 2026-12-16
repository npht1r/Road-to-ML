import numpy as np

scores = np.array([45, 80, 35, 90, 60, 25, 100])


print(np.where(scores > 70))
print(scores[np.where(scores > 70)])

print(np.where(scores < 50,50,scores))

print(np.where(scores >= 50,"Pass","Fail"))
