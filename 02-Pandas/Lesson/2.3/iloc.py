import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna", "Bob"],
    "Age": [19, 20, 22, 21, 18, 23],
    "Score": [92, 75, np.nan, 88, 64, 95],
    "Department": ["AI", "Cyber", "AI", "Cyber", "AI", "AI"]
}, index=[105, 101, 110, 103, 108, 102])


print(df.iloc[0])
print(df.iloc[0,2])
print(df.iloc[[0,3], [0,2]])
print(df.iloc[1:4, 0:3])