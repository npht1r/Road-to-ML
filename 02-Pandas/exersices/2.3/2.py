import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike", "Tom", "Anna", "Bob"],
    "Age": [19, 20, 22, 21, 18, 23],
    "Score": [92, 75, np.nan, 88, 64, 95],
    "Department": ["AI", "Cyber", "AI", "Cyber", "AI", "AI"]
}, index=[105, 101, 110, 103, 108, 102])

print("===== FEATURES =====")
x = pd.DataFrame(df.iloc[-3:,[1,2]])
print(x)

print("===== TARGET =====")
y = pd.Series(df.iloc[-3:,3])
print(y)

print("===== INSPECTION =====")
print("X Shape :",x.shape)
print("X Ndim :",x.ndim)
print("y Shape :",y.shape)
print("y Ndim :",y.ndim)
print("Last Score :",df.iat[-1,2])