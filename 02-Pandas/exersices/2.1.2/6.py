import pandas as pd
import numpy as np

s = pd.Series(
    [100, 200, 300, 400],
    index=["A", "B", "C", "D"],
    name="Income",
    dtype="int64"
)

contition = {
    "Shape":s.shape,
    "Dimension":s.ndim,
    "Size":s.size,
    "Data Type":s.dtype,
    "Index":s.index.to_list(),
    "Values":s.values,
    "Name":s.name,
    "Empty":s.empty
}

for (x,y) in contition.items():
    print(x,":",y)

