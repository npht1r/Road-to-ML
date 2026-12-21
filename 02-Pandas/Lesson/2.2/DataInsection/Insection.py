import pandas as pd
import numpy as np




df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna", "John"],
    "Age": [19, 20, 19, 21, np.nan, 20],
    "Score": [80, 90, np.nan, 70, 90, 90],
    "Team": ["Red", "Blue", "Red", np.nan, "Blue", "Blue"]
})

print("---------Data----------")
print(df)
print("-----------------------")
print(df.head(2)) #From Top
print(df.tail(2)) #From Down
print("-----------------------")
print(df.sample(2,random_state=42))
print("-----------------------")
df.info()
print("-----------------------")
print(df.describe(include="all"))
#print(df["Age"].describe())
print("-----------------------")

print(df.isna())
print(df.isna().sum())
print(df.isna().sum().sum())

print("-----------------------")

print(df.count())
print(df.count().sum())

print("-----------------------")

print(df.duplicated())
print(df.duplicated().sum())

print("-----------------------")

print(df["Name"].unique())
print(df["Age"].nunique())
print(df["Age"].nunique(dropna=False))

print("-----------------------")
print(df["Age"].value_counts())