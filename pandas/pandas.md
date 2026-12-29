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