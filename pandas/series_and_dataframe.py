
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



# Create student dataset
data = {
    "Name": ["Amit", "Riya", "Neha", "Rahul", "Priya"],
    "Age": [20, 19, 21, 20, 19],
    "Marks": [85, 92, 78, 88, 95]
}

df = pd.DataFrame(data)

# 1. Students scoring above 85
print("\nStudents scoring above 85:")
print(df[df["Marks"] > 85])

# 2. Students aged 20
print("\nStudents aged 20:")
print(df[df["Age"] == 20])

# 3. Students aged above 19 AND marks above 80
print("\nStudents satisfying both conditions:")
print(df[(df["Age"] > 19) & (df["Marks"] > 80)])

# 4. Sort marks in descending order
print("\nMarks in descending order:")
print(df.sort_values(by="Marks", ascending=False))

# 5. Add a missing value
df.loc[2, "Marks"] = None

print("\nDataset with missing values:")
print(df)

# 6. Check missing values
print("\nMissing values:")
print(df.isnull())

# 7. Replace missing values
print("\nAfter filling missing values:")
print(df.fillna(0))


#day 4

# Create student dataset
data = {
    "Name": ["Amit", "Riya", "Neha", "Rahul", "Priya"],
    "Department": ["Computer", "IT", "Computer", "IT", "Computer"],
    "Marks": [85, 92, 78, 88, 95]
}

df = pd.DataFrame(data)

print("STUDENT DATA")
print(df)

# 1. Count students in each department
print("\nStudent Count:")
print(df.groupby("Department")["Name"].count())

# 2. Total marks by department
print("\nTotal Marks:")
print(df.groupby("Department")["Marks"].sum())

# 3. Average marks by department
print("\nAverage Marks:")
print(df.groupby("Department")["Marks"].mean())

# 4. Highest marks by department
print("\nHighest Marks:")
print(df.groupby("Department")["Marks"].max())

# 5. Complete department summary
print("\nDepartment Summary:")
print(
    df.groupby("Department")["Marks"].agg(
        ["count", "mean", "min", "max"]
    )
)

#day 5

# 1. Create student dataset
data = {
    "Name": ["Amit", "Riya", "Neha", "Rahul", "Priya"],
    "Age": [20, 19, 21, 20, 19],
    "Marks": [85, 92, 78, 88, 95]
}

df = pd.DataFrame(data)

# 2. Save DataFrame as CSV
df.to_csv("students.csv", index=False)

print("Dataset saved successfully!")

# 3. Read CSV file
students = pd.read_csv("students.csv")

print("\nComplete Dataset:")
print(students)

# 4. Display first two records
print("\nFirst Two Records:")
print(students.head(2))

# 5. Display last two records
print("\nLast Two Records:")
print(students.tail(2))

# 6. Display dataset information
print("\nDataset Information:")
students.info()

# 7. Display statistical summary
print("\nStatistical Summary:")
print(students.describe())

import pandas as pd

data = {
    "Name": ["Riya", "Amit", "Riya", "Neha", "Amit"],
    "Marks": [90, 75, 90, 85, 75],
    "Age": [19, 20, 19, 21, 20]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

print("\nDuplicate Records:")
print(df.duplicated())

df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

df.rename(columns={"Marks": "Score"}, inplace=True)

print("\nAfter Renaming Column:")
print(df)

print("\nData Types:")
print(df.dtypes)