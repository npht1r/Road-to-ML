import numpy as np
import pandas as pd

df = pd.DataFrame(
    {
    "Age": [19, 20, 21],
    "Score": [90, 85, 95],
    "Income": [1000, 2000, 3000]
    },
    index=["A", "B", "C"],
    dtype="int64"
)

condition = {
    "Shape":df.shape,
    "Dimension":df.ndim,
    "Size":df.size,
    "Index":df.index.tolist(),
    "Columns":df.columns.tolist(),
    "Empty":df.empty,
    "Data Types":df.dtypes,
    "Value":df.to_numpy()
}

for (x,y) in condition.items():
    if (x=="Data Types" or x =="Value"):
        print(x,":")
        print(y)
    else:
        print(x,":",y)

