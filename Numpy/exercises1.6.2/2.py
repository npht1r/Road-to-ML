import numpy as np

names = np.array(["John", "Mike", "Sarah", "David", "Alice"])

scores = np.array([80, 45, 90, 60, 75])


print(scores[np.argsort(scores)])
print(names[np.argsort(scores)])

print(names[np.argsort(scores)[::-1]])