import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna", "Bob"],
    "Age": [19, 20, 22, 21, 18, 23],
    "Score": [92, 75, np.nan, 88, 64, 95],
    "Department": ["AI", "Cyber", "AI", "Cyber", "AI", "AI"]
}, index=[105, 101, 110, 103, 108, 102])

print(df)
print(df.loc[103])
print(df.loc[103,"Age"])
print(df.loc[[103,102],["Age","Score"]])
print(df.loc[101:108,"Name":"Score"])
