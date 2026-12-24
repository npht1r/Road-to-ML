import pandas as pd
import numpy as np



df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])

print(df)
####################### ADD ##############################
df["Kuy"] = [49,52,54]
df["Hee"] = 10
print(df)

df["FinalScore"] = df["Score"] + df["Kuy"]
print(df)

s = pd.Series([10, 20, 30], index=[103, 101, 102])
df["Bonus"] = s
print(df)

df.insert(1,"Yed",[5,2,1])
print(df)

################### Edit ###########################

df["Score"] = df["Score"] + 10
print(df)

df.loc[102, "Score"] = 60


df.loc[df["Score"] < 80, "Score"] = 80
print(df)