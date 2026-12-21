import numpy as np
import pandas as pd

data = [
    {"Name": "Alex", "Age": 19, "Score": 90},
    {"Name": "John", "Age": 20},
    {"Name": "Mike", "Score": 95}
]

df = pd.DataFrame(data)

print(df)