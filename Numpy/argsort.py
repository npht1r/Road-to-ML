import numpy as np

scores = np.array([80, 45, 90, 60])

result = np.argsort(scores)

print(result)

names = np.array(["John", "Mike", "Sarah", "David"])
scores = np.array([80, 45, 90, 60])

index = np.argsort(scores)

s_name =  names[index]
s_score = scores[index]

print(s_name)
print(s_score)