import numpy as np

names = np.array([
    "John",
    "Mike",
    "Sarah",
    "David",
    "Alice",
    "Bob"
])

scores = np.array([85, 45, 95, 70, 85, 60])

print(names[np.argsort(scores)[::-1]])
print(names[np.where(scores>=50)])
print(np.where(scores<50,50,scores))

value , count = np.unique(scores,return_counts=True)

print(value)
print(count)