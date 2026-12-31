
import pandas as pd

# DataFrame 1
students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Riya", "Amit", "Neha"]
})

# DataFrame 2
marks = pd.DataFrame({
    "ID": [1, 2, 3],
    "Marks": [90, 85, 92]
})

# 1. Merge
merged = pd.merge(students, marks, on="ID")

print("Merged Data:")
print(merged)

# 2. Concatenate
df1 = pd.DataFrame({"Name": ["Riya", "Amit"]})
df2 = pd.DataFrame({"Name": ["Neha", "Rahul"]})

combined = pd.concat([df1, df2], ignore_index=True)

print("\nConcatenated Data:")
print(combined)

# 3. Join
student_names = pd.DataFrame(
    {"Name": ["Riya", "Amit"]},
    index=[1, 2]
)

student_marks = pd.DataFrame(
    {"Marks": [90, 85]},
    index=[1, 2]
)

joined = student_names.join(student_marks)

print("\nJoined Data:")
print(joined)


import pandas as pd

students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Riya", "Amit", "Neha"]
})

marks = pd.DataFrame({
    "ID": [1, 2, 4],
    "Marks": [90, 85, 88]
})

# Try all four merge types

inner = pd.merge(students, marks, on="ID", how="inner")
left = pd.merge(students, marks, on="ID", how="left")
right = pd.merge(students, marks, on="ID", how="right")
outer = pd.merge(students, marks, on="ID", how="outer")

print("INNER MERGE")
print(inner)

print("\nLEFT MERGE")
print(left)

print("\nRIGHT MERGE")
print(right)

print("\nOUTER MERGE")
print(outer)