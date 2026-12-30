import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna"],
    "Age": [19, 20, 21, 22, 20],
    "Score": [90, 75, 85, 95, np.nan],
    "Department": ["AI", "Cyber", "Web", "AI", "Cyber"]
})

print("########### DATA ##################")
print(df,"\n")
####################################  isin()  #############################################

mask = (df["Department"] == "AI") | (df["Department"] == "Cyber")
print(df[mask])
mask = df["Department"].isin(["AI","Cyber"])
print(df[mask])

#################################### Between ##########################################

mask = df["Score"].between(80, 90)
print(df[mask])

mask = df.query("Age >= 20 and Score >= 80")
mask = (df["Age"] >= 20) & (df["Score"] >= 80)