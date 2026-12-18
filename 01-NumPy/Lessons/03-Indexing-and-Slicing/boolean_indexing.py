import numpy as np

scores = np.array([45, 80, 65, 90, 35, 75])

result = scores > 50

print(result)

print(scores[scores > 70])

result2 = scores[(scores > 50)  & (scores < 90)]
print(result2)