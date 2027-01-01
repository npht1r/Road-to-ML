import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna"],
    "Age": [19, 20, 21, 22, 20],
    "Score": [90, 75, 85, 95, np.nan],
    "Department": ["AI", "Cyber", "Web", "AI", "Cyber"]
})

print(df)
df = df.dropna()
print(df)

df = df.dropna(how="all")
df = df.dropna(axis=1)
df = df.dropna(subset=["Score"])
df = df.dropna(thresh=3)