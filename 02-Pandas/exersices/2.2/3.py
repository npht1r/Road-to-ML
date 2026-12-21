import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David","Emma", "Frank", "Bob", "Grace"],
    "Age": [19, 20, np.nan, 22, 21, 23, 20, 19],
    "Score": [70, 90, 80, np.nan, 100, 60, 90, np.nan],
    "Department": ["AI", "Cyber", "AI", "Cyber","AI", np.nan, "Cyber", "AI"]
})
print("===== SCORE STATISTICS =====")
print(df["Score"].describe())
print("\n")

print("===== DEPARTMENT ANALYSIS =====")
print("Unique Departments    :",df["Department"].nunique())

print("Department Counts     :")
for x,y in df["Department"].value_counts(dropna=False).items():
    print(x,':',y)

print("Department Percentage :")
for x,y in df["Department"].value_counts(normalize=True,dropna=False).items():
    print(x,':',f"{y*100:.2f}%")
