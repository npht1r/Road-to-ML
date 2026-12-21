import numpy as np
import pandas as pd 

data = [
    [80, 90],
    [75, 85],
    [95, 100]
]

df = pd.DataFrame(data,index=["Alex","John","Mike"],columns=["Math","Python"])

print(df)