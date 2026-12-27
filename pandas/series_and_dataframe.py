
# PANDAS DAY 1: BASICS
# Series and DataFrames

import pandas as pd

# 1. Check Pandas version
print("Pandas Version:")
print(pd.__version__)


# 2. Create a Pandas Series
marks = pd.Series([78, 85, 92, 67, 88])

print("\nStudent Marks:")
print(marks)


# 3. Create a Series with custom indexes
subjects = pd.Series(
    [78, 85, 92],
    index=["Maths", "Python", "DBMS"]
)

print("\nSubject Marks:")
print(subjects)

# Access a value using its index
print("\nPython Marks:")
print(subjects["Python"])


# 4. Create a DataFrame
data = {
    "Name": ["Amit", "Riya", "Neha"],
    "Age": [20, 19, 21],
    "Marks": [85, 92, 78]
}

df = pd.DataFrame(data)

print("\nStudent DataFrame:")
print(df)

# DAY 2: DATAFRAME PROPERTIES



data = {
    "Name": ["Amit", "Riya", "Neha"],
    "Age": [20, 19, 21],
    "Marks": [85.5, 92.0, 78.5]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nShape:")
print(df.shape)

print("\nSize:")
print(df.size)

print("\nColumns:")
print(df.columns)

print("\nIndex:")
print(df.index)

print("\nData Types:")
print(df.dtypes)

# Selecting columns
print(df["Name"])

# Selecting multiple columns
print(df[["Name", "Marks"]])

# Selecting rows
print(df.loc[1])
print(df.iloc[2])

# Selecting a specific value
print(df.loc[1, "Marks"])
print(df.iloc[2, 1])