import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna"],
    "Age": [19, 20, 21, 22, 20],
    "Score": [90, 75, 85, 95, np.nan],
    "Department": ["AI", "Cyber", "Web", "AI", "Cyber"]
})

print(df)
print("=====================================")
df = df.sort_values(
    by=["Score","Age"],
    ascending=False,
    na_position="last"
)

print(df)

print("=====================================")
df2 = df.sort_index(ascending=True)
print(df2)