import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David","Emma", "Frank", "Bob", "Grace"],
    "Age": [19, 20, np.nan, 22, 21, 23, 20, 19],
    "Score": [70, 90, 80, np.nan, 100, 60, 90, np.nan],
    "Department": ["AI", "Cyber", "AI", "Cyber","AI", np.nan, "Cyber", "AI"]
})

print("===== MISSING VALUES =====")
for x,y in df.isna().sum().items():
    print(x, ":", y)

print("===== NON-MISSING VALUES =====")
for x,y in df.count().items():
    print(x,":",y)

print("===== DATA QUALITY SUMMARY =====")
print("Total Missing Values :",df.isna().sum().sum())
print("Missing Percentage   :",end=" ")
if(df.size != 0):
    x = float((df.isna().sum().sum() / df.size)*100)
    print(f"{x:.2f}%")
else :
    print(f"{0:.2f}%")

print("uplicate Rows        :",df.duplicated().sum())
print("Unique Rows          :",df.shape[0] - df.duplicated().sum())
