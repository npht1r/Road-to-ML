import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])

df = df.rename(columns={
    "Name": "Student",
    "Score": "ExamScore"
})

df = df.rename(index={
    101: "A",
    102: "HEE",
    103: 202
})


# Change All
df.columns = ["Student", "StudentAge", "ExamScore"]

#####################################################
df = pd.DataFrame({
    "Name": ["Alex", "John", "Mike"],
    "Age": [19, 20, 21],
    "Score": [80, 90, 75]
}, index=[101, 102, 103])


#new2_df = df.set_index("Name", drop=False)
#print(new1_df)
#print(new2_df)
new = df.reset_index()
print(new)

new = df.reset_index(drop=True)
print(new)
