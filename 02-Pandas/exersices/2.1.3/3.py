import numpy as np
import pandas as pd 

array = np.arange(1,13).reshape(4,3)
df = pd.DataFrame(array,columns=["A","B","C"])
print(df)

