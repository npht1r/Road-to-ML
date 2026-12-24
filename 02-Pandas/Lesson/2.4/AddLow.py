import pandas as pd
import numpy as np



df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])

print(df)
####################### ADD ##############################
df.loc[104] = ["Hippo",20,90]
print(df)