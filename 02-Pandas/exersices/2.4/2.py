import pandas as pd
import numpy as np

df1 = pd.DataFrame({
    "Product": ["Keyboard", "Mouse", "Monitor", "USB"],
    "Price": [1200, 500, 4500, 200],
    "Quantity": [3, 5, 2, 0],
    "Category": ["Gaming", "Gaming", "Display", "Accessory"]
}, index=[201, 205, 202, 208])

df1.index.name = "ProductID"

processed_df = df1.copy()

processed_df = processed_df.reset_index()
processed_df = processed_df.set_index("Product")

processed_df.drop(columns=["ProductID","Category"],inplace=True)
processed_df = processed_df.rename(columns={
    "Quantity" : "Stock"
})
mask = np.where((processed_df["Stock"] > 0).to_numpy(),1,0)
print(mask)
processed_df.insert(2,"Instock",mask)
processed_df["StockValue"] = processed_df["Price"] * processed_df["Stock"]

print("===== PROCESSED DATASET =====")
print(processed_df)

print("===== DATASET SUMMARY =====")
print("Total Products    :",processed_df.shape[0])
print("Total Features    :",processed_df.shape[1])
print("In-Stock Products :",processed_df["Instock"].sum())
print("Out of Stock      :",processed_df.shape[0]-processed_df["Instock"].sum())
print("Total Stock Value :",processed_df["StockValue"].sum())

print("===== ORIGINAL DATASET VERIFICATION =====")
print("Original Shape     :",df1.shape)
print("Original Columns   :",df1.columns.tolist())
print("Original Index     :",df1.index.tolist())
if((df1.shape == (4,4)) & (df1.columns.tolist() == ['Product', 'Price', 'Quantity', 'Category']) & (df1.index.tolist() == [201, 205, 202, 208])):
    print("Original Unchanged : PASS")
else:
    print("Original Unchanged : FAIL")

