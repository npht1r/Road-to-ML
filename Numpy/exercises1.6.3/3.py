import numpy as np

scores = np.array([45, 80, 65, 90, 35, 75, 100])

print(scores[(scores>=50) & (scores<=90)])
print(scores[(scores>90) | (scores<50)])
print(scores[~(scores<60)])
print(scores[(scores>50) & (scores%2==0)])