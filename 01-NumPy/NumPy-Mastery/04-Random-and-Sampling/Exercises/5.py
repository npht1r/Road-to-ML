import numpy as np

names = np.array([
    "John",
    "Mike",
    "Sarah",
    "David",
    "Alice",
    "Bob",
    "Emma",
    "Chris",
    "Anna",
    "Peter"
])

scores = np.array([
    85, 60, 95, 45, 80,
    70, 90, 55, 75, 100
])

rng = np.random.default_rng(42)

index = rng.permutation(len(scores))
index2 = index[:5]


print(names[index2])
print(scores[index2])

train_index = index[:7]
test_index = index[7:]

print("Train Data : ")
print(names[train_index])
print(scores[train_index])

print("Test Data : ")
print(names[test_index])
print(scores[test_index])
