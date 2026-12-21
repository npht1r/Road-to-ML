import pandas as pd
import numpy as np

s = pd.Series(
    [90, 85, 70],
    index=["Math","Chem","Fuck"],
    dtype="int64",
    name="kuytable"
    )

n = s.to_numpy()
print(s)
print(n)