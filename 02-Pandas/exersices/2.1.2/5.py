import pandas as pd
import numpy as np

array = np.arange(10,51,10)

s = pd.Series(array,dtype="float64",name="Numbers")

print(s)