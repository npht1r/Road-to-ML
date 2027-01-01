import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F", "G"],
    "Department": ["AI", "Cyber", "AI", "Cyber", "AI", "AI", "Web"],
    "Age": [20, 21, 19, 22, 20, 23, 21],
    "Score": [92, 88, 92, 70, np.nan, 88, 99]
}, index=[101, 102, 103, 104, 105, 106, 107])

mask = (df["Department"].isin(["AI", "Cyber"])) & (df["Age"] >= 19) & (df["Score"].between(80,100,inclusive="both")) & (~df["Score"].isna().to_numpy())

new_df = df[mask]

new_df = new_df.sort_values(
    ascending=[False,True],
    by=["Score","Age"],
)

print("===== QUALIFIED CANDIDATES =====")
print(new_df)

print("===== TOP 3 CANDIDATES =====")
print(new_df.head(3))

print("===== SUMMARY =====")
print("Total Candidates :",df.shape[0])
print("Qualified Candidates :",new_df.shape[0])
print("Rejected Candidates :",df.shape[0]-new_df.shape[0])
if(new_df.shape[0]==0):
    print("Qualified Percentage : 0.00%")
else:
    print("Qualified Percentage :",f"{((new_df.shape[0]/df.shape[0])*100):.2f}%")