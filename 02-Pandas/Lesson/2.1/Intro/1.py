import pandas as pd

data1 = {
    "Name": ["Naphat", "John", "Alex", "Mike"],
    "Age": [19, 20, 18, 21],
    "Score": [95, 82, 76, 88]
}

df1 = pd.DataFrame(data1)

data2 = [[1,2],[4,2],[6,4],[5,2]]

df2 = pd.DataFrame(data2)

print(df1)
print(df2)