import numpy as np

scores = np.array([45, 80, 65, 90, 35, 75, 100])

mask = scores > 70

print(scores[mask])

#print(scores[scores>70])

result = scores[(scores > 60) & (scores < 90)]

print(result)