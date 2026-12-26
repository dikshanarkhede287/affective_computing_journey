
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
