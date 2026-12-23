import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna", "Bob"],
    "Age": [19, 20, 22, 21, 18, 23],
    "Score": [92, 75, np.nan, 88, 64, 95],
    "Department": ["AI", "Cyber", "AI", "Cyber", "AI", "AI"]
}, index=[105, 101, 110, 103, 108, 102])

ai = (df["Department"] == "AI") & (df["Score"]  >= 90)
cyber = (df["Department"] == "Cyber") & (df["Age"] >= 21)

print("===== QUALIFIED STUDENTS =====")
qual = df[ai|cyber]
print(df[ai | cyber])

print("===== INCOMPLETE RECORDS =====")
mask = df["Score"].isna()
print(df.loc[mask,["Name","Score"]])

print("Total Students :",df.shape[0])
print("Qualified Students",qual.shape[0])
print("Unqualified Students",df.shape[0] - qual.shape[0])
print("Missing Scores",df[mask].shape[0])
if(df.shape[0] == 0):
    print("Qualified Percentage",f"{0:.2f}%")
else:
    print("Qualified Percentage",f"{((qual.shape[0]/df.shape[0]) * 100):.2f}%")