import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna"],
    "Age": [19, 20, 21, 22, 20],
    "Score": [90, 75, 85, 95, np.nan],
    "Department": ["AI", "Cyber", "Web", "AI", "Cyber"]
})

print(df)

df = df.fillna(0)
df["Score"] = df["Score"].fillna(0)
print(df)

df["Score"] = df["Score"].fillna(df["Score"].mean())

df = df.fillna({
    "Age": df["Age"].median(),
    "Score": df["Score"].mean(),
    "Department": "Unknown"
})