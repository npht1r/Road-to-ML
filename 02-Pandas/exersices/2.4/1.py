import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Product": ["Keyboard", "Mouse", "Monitor", "USB"],
    "Price": [1200, 500, 4500, 200],
    "Quantity": [3, 5, 2, 0],
    "Category": ["Gaming", "Gaming", "Display", "Accessory"]
}, index=[201, 205, 202, 208])

df.index.name = "ProductID"


df.loc[205,"Quantity"] = 8
df.loc[201,"Price"] += 100
df.loc[210] = ["Webcam",1500,4,"Accessory"]
df.drop(index=[208],inplace=True)
df = df.rename(columns={
    "Price" : "UnitPrice",
    "Quantity" : "Stock"
})
df["TotalValue"] = df["UnitPrice"] * df["Stock"]

print("===== UPDATED INVENTORY =====")
print(df)

print("===== INVENTORY SUMMARY =====")
print("Total Products        :",df.shape[0])
print("Total Stock           :",df["Stock"].sum())
print("Total Inventory Value :",df["TotalValue"].sum())

