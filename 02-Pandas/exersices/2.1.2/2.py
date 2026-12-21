import pandas as pd
import numpy as np

scores = [90, 85, 78, 95]
subjects = ["Math", "English", "Physics", "Python"]

s = pd.Series(scores,index=subjects)

print(s)