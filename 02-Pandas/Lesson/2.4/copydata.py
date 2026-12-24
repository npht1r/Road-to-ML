import pandas as pd
import numpy as np



df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])


df2 = df

df2.loc[102] = ["Kuy",99,0]

print(df)
print(df2)

#######################################

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])


df2 = df.copy()

df2.loc[102] = ["Kuy",99,0]

print(df)
print(df2)