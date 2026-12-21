import pandas as pd
import numpy as np

#From Dict
data = {
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [95, 80, 90]
}
df = pd.DataFrame(data)
print(df)

#From List
data = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
df = pd.DataFrame(data,columns=["A", "B", "C"],index=["a","b","c"])
print(df)

#From Numpy
arr = np.arange(1, 7).reshape(2, 3)
df = pd.DataFrame(arr, columns=["A", "B", "C"],index=["a","b"])
print(df)


#Nan
data = [
    {"Name": "Alex", "Score": 90},
    {"Name": "John"},
    {"Name": "Mike", "Score": 95}
]

df = pd.DataFrame(data)
print(df)

#Series
s1 = pd.Series([90, 85, 95], index=["A", "B", "C"])
s2 = pd.Series([19, 20, 21], index=["A", "B", "C"])

df1 = pd.DataFrame({
    "Score": s1,
    "Age": s2
})

s3 = pd.Series([90, 85, 95], index=["A", "X", "S"])
s4 = pd.Series([19, 20, 21], index=["Z", "F", "E"])

df2 = pd.DataFrame({
    "Score": s3,
    "Age": s4
})

print(df1)
print(df2)

#Basic

data = [
    [1,2,3],
    [5,2,1],
    [7,4,8],
    [9,6,1]
]

table = pd.DataFrame(data, index=["A","B","C","D"],columns=['a','b','c'])

print(table)

#asdw
data = [
    [90, 80],
    [75, 95],
    [85, 90]
]

df = pd.DataFrame(
    data,
    index=["Alex", "John", "Mike"],
    columns=["Math", "Python"]
)

print(df)