import pandas as pd
import numpy as np

data = {
    "Apple": 30,
    "Banana": 15,
    "Orange": 25
}

s = pd.Series(data,name="Price")

print(s)