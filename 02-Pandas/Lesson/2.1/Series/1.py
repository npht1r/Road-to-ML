import pandas as pd

s1 = pd.Series([10, 20, 300],index=["Math","Chem","Fuck"])
s2 = pd.Series(
    {
        "name":"hippo",
        "score":12,
        "age":20
    }
)

s = pd.Series(
    [90, 85, 70],
    index=["Math","Chem","Fuck"],
    dtype="int64",
    name="kuytable"
    )

print(s)