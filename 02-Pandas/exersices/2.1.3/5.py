import numpy as np
import pandas as pd

s1 = pd.Series(
    [90, 80, 70],
    index=["A", "B", "C"]
)

s2 = pd.Series(
    [20, 21, 19],
    index=["C", "A", "B"]
)

df = pd.DataFrame({
    "Score" : s1,
    "Age" : s2
})

print(df)