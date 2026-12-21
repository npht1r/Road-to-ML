import numpy as np
import pandas as pd 

data = {
    "Name": ["Alex", "John", "Mike", "Tom"],
    "Age": [19, 20, 18, 21],
    "Score": [90, 85, 95, 80]
}

df = pd.DataFrame(data)

print(df)