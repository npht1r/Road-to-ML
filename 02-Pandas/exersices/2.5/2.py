import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["A", "B", "C", "D", "E", "F", "B", "G"],
    "Department": ["AI", "Cyber", "AI", "Cyber",
                   "AI", "Cyber", "Cyber", "AI"],
    "Age": [19, 20, 22, 21, 18, 23, 20, 24],
    "Score": ["90", "85", "bad", "105", None, "75", "85", "95"],
    "Income": [1000, 2000, np.inf, 1800, 0, 1500, 2000, 2500]
}, index=[101, 102, 103, 104, 105, 106, 107, 108])

original_df = df.copy()

df = df.drop_duplicates(keep="first")
df["Score"] = pd.to_numeric(df["Score"],errors="coerce")
df["Score"] = np.where(df["Score"].between(0,100,inclusive="both"),df["Score"],np.nan)
df["Income"] = np.where(((df["Income"]>0) & (np.isfinite(df["Income"]))),df["Income"],np.nan) 
df = df.replace([-np.inf,np.inf],np.nan)

med_score = df["Score"].median()
med_income = df["Income"].median()
if pd.isna(med_score) or pd.isna(med_income):
    print("CLEANING FAILED")
    exit()

df["Score"] = df["Score"].replace(np.nan,med_score)
df["Income"] = df["Income"].replace(np.nan,med_income)

print("===== CLEANED DATASET =====")
print(df)

ori_row = original_df.shape[0]
duplicate_row = original_df.shape[0]-df.shape[0]
remain_nan = df.isna().sum().sum()
remain_inf = df.isin([np.inf, -np.inf]).sum().sum()
print("===== CLEANING SUMMARY =====")
print("Original Rows          :",ori_row)
print("Duplicate Rows Removed :",duplicate_row)
print("Cleaned Rows           :",ori_row-duplicate_row)
print("Score Median           :",med_score)
print("Income Median          :",med_income)
print("Remaining Missing      :",remain_nan)

print("===== DATA VALIDATION =====")
if(remain_nan == 0):
    print("Missing Values : PASS")
else:
    print("Missing Values : FAIL")

if(remain_inf == 0):
    print("Infinity Values: PASS")
else:
    print("Infinity Values: FAIL")

if(df.drop_duplicates().shape[0] == df.shape[0]):
    print("Duplicate Rows : PASS")
else:
    print("Duplicate Rows : FAIL")

if(np.sum(~df["Score"].between(0,100).to_numpy()) == 0):
    print("Score Range    : PASS")
else:
    print("Score Range    : FAIL")

if(np.sum(~(df["Income"]>0).to_numpy()) == 0):
    print("Income Range   : PASS")
else:
    print("Income Range   : FAIL")