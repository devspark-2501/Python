import pandas as pd

data = [100, 102, 104]
series = pd.Series(data, index=['a', 'b', 'c'])
print(series)

import pandas as pd

data = {
    "Name": ["Tanush", "Rahul", "Aman", "Riya"],
    "Age": [16, 17, 16, 17],
    "Marks": [85, 92, 76, 95]
}

df = pd.DataFrame(data)

# 1. Add a new column
df["City"] = ["Bhopal", "Delhi", "Mumbai", "Jaipur"]

# 2. Add a new row
df.loc[len(df)] = ["Karan", 17, 88, "Pune"]

# Display updated DataFrame
print(df)