import numpy as np

scores = np.array([80, 45, 90, 60, 75])

result = np.where(scores > 70)

print(result)

a = scores[result]
print(a)

scores = np.array([80, 45, 90, 60, 75])

result = np.where(scores >= 70, "Pass", "Fail")
print(result)

scores = np.array([80, 45, 90, 30, 75])
result = np.where(scores < 50, 50, scores)
print(result)