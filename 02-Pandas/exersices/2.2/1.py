import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David","Emma", "Frank", "Bob", "Grace"],
    "Age": [19, 20, np.nan, 22, 21, 23, 20, 19],
    "Score": [70, 90, 80, np.nan, 100, 60, 90, np.nan],
    "Department": ["AI", "Cyber", "AI", "Cyber","AI", np.nan, "Cyber", "AI"]
})

print("===== FIRST 3 ROWS =====")
print(df.head(3))
print("\n")

print("===== LAST 2 ROWS =====")
print(df.tail(2))
print("\n")

print("===== DATASET OVERVIEW =====")
print("Total Rows    : ",df.shape[0])
print("Total Columns : ",df.shape[1])
print("Total Elements:",df.size)
print("Dimensions    : ",df.ndim)
print("Column Names  : ",df.columns.tolist())
print("Empty Dataset : ",df.empty)