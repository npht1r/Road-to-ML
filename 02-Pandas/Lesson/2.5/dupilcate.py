import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna"],
    "Age": [19, 20, 21, 22, 20],
    "Score": [90, 75, 85, 95, np.nan],
    "Department": ["AI", "Cyber", "Web", "AI", "Cyber"],
})

print(df)

df = df.drop_duplicates()
df.loc[5] = ["hippo",20,99,"Thife"]
df.loc[6] = ["hippo",20,99,"Thife"]
df = df.drop_duplicates(keep='first')
df = df.drop_duplicates(keep='last')
print(df)
df.loc[5] = ["hippo",20,99,"Thife"]
df.loc[6] = ["hippo",20,99,"Thife"]
df = df.drop_duplicates(keep=False)
print(df)