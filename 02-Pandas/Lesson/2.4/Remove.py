import pandas as pd
import numpy as np



df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])

print(df)
####################### Remove ##############################

new1_df = df.drop(columns=["Age"])
new2_df = df.drop(index=[101,102])

new3_df = df.drop(
    index=[101, 103],
    columns=["Age", "Score"]
)

df.drop(columns=["Age"], inplace=True)