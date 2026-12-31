# Pandas Notes

## Day 1: Introduction to Pandas

### 1. What is Pandas?
Pandas is a Python library used for data manipulation and analysis.

**Uses:**
- Reading datasets
- Organising data
- Handling missing values
- Filtering and sorting
- Statistical analysis

### 2. Importing Pandas
`import pandas as pd`

### 3. Pandas Series
A Series is a one-dimensional labelled data structure.

- Contains values and indexes.
- Can have custom indexes.
- Created using `pd.Series()`.

### 4. Pandas DataFrame
A DataFrame is a two-dimensional labelled data structure.

- Contains rows and columns.
- Similar to a spreadsheet or database table.
- Created using `pd.DataFrame()`.

### 5. Series vs DataFrame
- Series: One-dimensional.
- DataFrame: Two-dimensional.

### Application in Affective Computing
Pandas helps organise and analyse emotion datasets containing text, labels, speaker information and other features.

## Day 2: DataFrame Properties and Selection

### 1. DataFrame Properties
- `df.shape` – Returns number of rows and columns.
- `df.size` – Returns total number of elements.
- `df.columns` – Returns column names.
- `df.index` – Returns row labels.
- `df.dtypes` – Returns data types of columns.

### 2. Selecting Columns
- `df["Name"]` – Selects one column as a Series.
- `df[["Name", "Marks"]]` – Selects multiple columns as a DataFrame.

### 3. Selecting Rows
- `df.loc[]` – Selects data using index labels.
- `df.iloc[]` – Selects data using integer positions.

### 4. Selecting Specific Values
- `df.loc[1, "Marks"]` – Selects a value using row label and column name.
- `df.iloc[1, 2]` – Selects a value using row and column positions.

### 5. Important Points
- Python indexing starts from 0.
- A single selected column generally returns a Series.
- Multiple selected columns return a DataFrame.
- `iloc` uses integer positions, while `loc` uses labels.

**Application:** DataFrame properties and selection help explore datasets and extract relevant information for data analysis and machine learning.

## Day 3: Filtering, Sorting and Missing Values

### 1. Filtering Rows
Filtering selects rows that satisfy a given condition.

`df[df["Marks"] > 85]`

### 2. Comparison Operators
- `>` – Greater than
- `<` – Less than
- `==` – Equal to
- `!=` – Not equal to
- `>=` – Greater than or equal to
- `<=` – Less than or equal to

### 3. Multiple Conditions
- `&` – AND: Both conditions must be True.
- `|` – OR: At least one condition must be True.
- `~` – NOT: Reverses a condition.

Use parentheses around individual conditions.

### 4. Sorting Data
`sort_values()` arranges rows based on column values.

- `ascending=True` – Smallest to largest.
- `ascending=False` – Largest to smallest.
- `by` – Specifies the column used for sorting.

### 5. Handling Missing Values
- `isnull()` – Identifies missing values.
- `dropna()` – Removes rows containing missing values by default.
- `fillna()` – Replaces missing values with specified values.

### 6. Importance in Data Analysis
Filtering, sorting and handling missing values help organise datasets and prepare clean, relevant data for machine learning.

**Application in Affective Computing:** These operations help filter emotion records, sort prediction confidence and identify incomplete emotion datasets.

## Day 4: Grouping and Aggregation

### 1. Grouping Data
`groupby()` groups rows based on common values in a column.

Example: `df.groupby("Department")`

### 2. Aggregation Functions
- `count()` – Counts non-missing values.
- `sum()` – Calculates the total.
- `mean()` – Calculates the average.
- `min()` – Finds the smallest value.
- `max()` – Finds the largest value.

### 3. Aggregation Using agg()
`agg()` applies multiple aggregation functions together.

Example:
`df.groupby("Department")["Marks"].agg(["count", "mean", "min", "max"])`

### 4. Importance in Data Analysis
Grouping and aggregation help summarise large datasets and compare different categories.

**Application in Affective Computing:** These functions can summarise emotion categories, count observations and calculate average model prediction confidence.

## Day 5: Reading and Writing CSV Files

### 1. CSV Files
CSV stands for Comma-Separated Values. It is a file format used to store tabular data.

### 2. Reading CSV Files
`pd.read_csv("students.csv")` reads a CSV file and loads it into a DataFrame.

### 3. Writing CSV Files
`df.to_csv("students.csv", index=False)` saves a DataFrame as a CSV file.

- `index=False` prevents row indexes from being saved.

### 4. Viewing Records
- `head()` – Displays the first five rows by default.
- `tail()` – Displays the last five rows by default.

### 5. Dataset Information
- `info()` – Displays column names, data types, non-null counts and memory usage.
- `describe()` – Provides statistical summaries of numerical columns, such as count, mean, standard deviation, minimum and maximum.

### 6. Importance in Data Analysis
These functions help load, inspect, understand and save datasets.

**Application in Affective Computing:** CSV handling helps work with emotion datasets, inspect their features and prepare data for machine learning.


### 1. Detecting Duplicates
- `duplicated()` – Identifies duplicate rows.
- Returns `True` for duplicate records and `False` otherwise.

### 2. Removing Duplicates
- `drop_duplicates()` – Removes duplicate rows.
- `inplace=True` – Modifies the original DataFrame.

### 3. Renaming Columns
`rename()` changes column names.

Example:
`df.rename(columns={"Marks": "Score"})`

### 4. Changing Data Types
`astype()` converts a column into a specified data type.

Example:
`df["Marks"].astype(int)`

### 5. Cleaning Text
- `str.strip()` – Removes extra spaces at the beginning and end.
- `str.lower()` – Converts text to lowercase.
- `str.upper()` – Converts text to uppercase.
- `str.title()` – Capitalises the first letter of each word.

### 6. Importance in Data Analysis
Data cleaning improves dataset consistency and helps prepare reliable data for machine learning.

**Application in Affective Computing:** Cleaning emotion datasets helps standardise text labels, remove duplicate records and prepare data for analysis.

## Day 7: Combining DataFrames

### 1. Concatenation
`pd.concat()` combines two or more DataFrames.

- `axis=0` – Combines vertically (rows).
- `axis=1` – Combines horizontally (columns).
- `ignore_index=True` – Resets row indexes.

### 2. Merging DataFrames
`pd.merge()` combines DataFrames using a common column.

Example:
`pd.merge(df1, df2, on="ID")`

### 3. Types of Merge
- **Inner:** Keeps matching records from both DataFrames.
- **Left:** Keeps all records from the left DataFrame.
- **Right:** Keeps all records from the right DataFrame.
- **Outer:** Keeps all records from both DataFrames.

Use `how` to specify the merge type.

### 4. Joining DataFrames
`df1.join(df2)` combines DataFrames using their indexes by default.

### 5. Difference Between concat(), merge() and join()

- `concat()` – Combines DataFrames along rows or columns.
- `merge()` – Combines DataFrames using common columns or keys.
- `join()` – Usually combines DataFrames using indexes.

### 6. Importance in Data Analysis
Combining DataFrames helps bring information from different datasets into one place.

**Application in Affective Computing:** Student, text, speaker and emotion-label datasets can be combined for further analysis and machine learning.