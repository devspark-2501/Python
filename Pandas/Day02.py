# DataFrames

import pandas as pd

# data = {
#     "Name": ["Tanush", "Rahul", "Aman", "Riya"],
#     "Age": [16, 17, 16, 17],
# }

# df = [pd.DataFrame(data, index=["Student1", "Student2", "Student3", "Student4"])]

# print(df)

# df = pd.read_csv(r"C:\TanushWork\Python\PythonProjectsAgain\data.csv")
# print(df)

# FileData = {
#     "Name": ["Bulbasaur", "Charmander", "Squirtle", "Pikachu", "Charmeleon", "Charizard", "Wartortle", "Blastoise", "Raichu", "Ivysaur"],
#     "Type": ["Grass", "Fire", "Water", "Electric", "Fire", "Fire", "Water", "Water", "Electric", "Grass"],
#     "HP": [45, 39, 44, 35, 58, 78, 59, 79, 60, 60],
#     "Height": [0.7, 0.6, 0.5, 0.4, 1.1, 1.7, 1.0, 1.6, 0.8, 1.0],
#     "Weight": [6.9, 8.5, 9.0, 6.0, 19.0, 90.5, 22.5, 85.5, 30.0, 13.0]
# }

# print(pd.DataFrame(FileData))


File = {
    "Name": ["John", "Alice", "Bob", "Eve"],
    "Age": [25, 30, 22, 28],
    "City": ["New York", "Los Angeles", "Chicago", "Houston"]
}

search = input("Enter the name to search: ")

df = pd.DataFrame(File)

result = df[
    df.astype(str).apply(
        lambda x: x.str.contains(search, case=False)
    ).any(axis=1)
]

print(result)