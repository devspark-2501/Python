import pandas as pd

FileData = {
    "Name": ["Bulbasaur", "Charmander", "Squirtle", "Pikachu", "Charmeleon", "Charizard", "Wartortle", "Blastoise", "Raichu", "Ivysaur"],
    "Type": ["Grass", "Fire", "Water", "Electric", "Fire", "Fire", "Water", "Water", "Electric", "Grass"],
    "HP": [45, 39, 44, 35, 58, 78, 59, 79, 60, 60],
    "Height": [0.7, 0.6, 0.5, 0.4, 1.1, 1.7, 1.0, 1.6, 0.8, 1.0],
    "Weight": [6.9, 8.5, 9.0, 6.0, 19.0, 90.5, 22.5, 85.5, 30.0, 13.0]
}

df = pd.DataFrame(FileData)

# Greater than
print(df[df["HP"] > 50])

# Less than
print(df[df["HP"] > 50])

# type = fire
print(df[df["Type"] == "Fire"])

# !type = fire
print(df[df["Type"] != "Fire"])

# & condition
print(df[(df["Type"] == "Fire") & (df["HP"] > 80)])

# or condition
print(df[(df["Type"] == "Fire") | (df["HP"] > 80)])

# multiple occurance
print(df[df["Type"].isin(["Fire", "Water", "Electric"])])

# between range
print(df[df["HP"].between(40, 60)])

# str contains
print(df[df["Name"].str.contains("char", case=False)])

# str startswith
print(df[df["Name"].str.startswith("C")])

# str lenght
print(df[df["Name"].str.len() > 8])

# dyanamic search
search = input("Enter Pokemon name: ")
print(df[df["Name"].str.contains(search, case=False, na=False)])

