# NumPy — Basics

## 1. Introduction to NumPy

- NumPy stands for Numerical Python.
- It is a Python library used for numerical calculations and scientific computing.
- It provides a powerful data structure called an array.
- NumPy is widely used in Data Science, Artificial Intelligence, Machine Learning and Data Analysis.

## 2. Why NumPy?

NumPy is useful because:

- It performs numerical calculations efficiently.
- It supports operations on entire arrays without writing explicit loops.
- It can handle large numerical datasets.
- It provides mathematical and statistical functions.
- It supports multidimensional arrays.

## 3. Python Lists vs NumPy Arrays

| Python Lists | NumPy Arrays |
|---|---|
| General-purpose collection | Designed for numerical calculations |
| Can contain different data types | Usually contain elements of a common data type |
| Element-wise calculations often require loops | Supports direct element-wise operations |
| Less efficient for large numerical computations | Generally more efficient for numerical computations |

## 4. Importing NumPy

NumPy must be imported before using its functions.

**Syntax:**

`import numpy as np`

- `import` is used to include a library.
- `numpy` is the library name.
- `np` is the commonly used alias for NumPy.

## 5. NumPy Arrays

An array is a collection of elements stored in an organised structure.

### Types of Arrays

- **1D Array:** A one-dimensional sequence of elements.
- **2D Array:** An array arranged in rows and columns.
- **3D Array:** An array containing multiple 2D arrays.

### Creating Arrays

| Function | Purpose |
|---|---|
| `np.array()` | Creates an array from a list or similar sequence |
| `np.zeros()` | Creates an array filled with zeros |
| `np.ones()` | Creates an array filled with ones |
| `np.arange()` | Creates a sequence using a specified step size |
| `np.linspace()` | Creates evenly spaced values between two endpoints |

### Important Difference

- `np.arange()` uses a step size and excludes the stop value.
- `np.linspace()` uses the required number of elements and includes the stop value by default.

## 6. NumPy Array Properties

NumPy provides properties to understand the structure of an array.

| Property | Meaning |
|---|---|
| `ndim` | Returns the number of dimensions |
| `shape` | Returns the size along each dimension |
| `size` | Returns the total number of elements |
| `dtype` | Returns the data type of array elements |

### Example of Shape

For an array with 3 rows and 4 columns:

- `ndim` = 2
- `shape` = (3, 4)
- `size` = 12

---

# NumPy : Array Indexing and Slicing

## 1. Array Indexing

**Definition:** Array indexing is the process of accessing individual elements from an array using their position (index).

- NumPy indexing starts from 0.
- The first element has index 0.
- The second element has index 1.
- Elements can be accessed using square brackets `[]`.

**Example:** `arr[0]` accesses the first element.

## 2. Negative Indexing

**Definition:** Negative indexing is used to access array elements starting from the end of an array.

- `-1` represents the last element.
- `-2` represents the second-last element.

It is useful when we want to access elements from the end without knowing the total length of the array.

## 3. Array Slicing

**Definition:** Array slicing is used to extract a portion or range of elements from an array.

**Syntax:**

`array[start:stop:step]`

Where:

- **Start:** Index from which slicing begins (included).
- **Stop:** Index where slicing ends (excluded).
- **Step:** Number of positions to move between selected elements.

### Common slicing operations

| Syntax | Purpose |
|---|---|
| `arr[:3]` | Selects the first three elements |
| `arr[2:]` | Selects elements from index 2 to the end |
| `arr[::2]` | Selects every second element |
| `arr[1:5:2]` | Selects elements from index 1, stopping before 5, with step 2 |

## 4. 2D Array Indexing

**Definition:** 2D array indexing is used to access individual elements in a two-dimensional array using row and column positions.

**Syntax:**

`array[row_index, column_index]`

- Row indexing starts from 0.
- Column indexing starts from 0.
- Both positions are specified inside square brackets.

### Accessing rows and columns

- `arr[0]` – Accesses the first row.
- `arr[:, 1]` – Accesses the second column.
- `arr[1, 2]` – Accesses the element in the second row and third column.

**Note:** The colon `:` represents all elements along that dimension.

---

## 5. 2D Array Slicing

**Definition:** 2D array slicing is used to select a specific range of rows and columns from a two-dimensional array.

**Syntax:**

`array[row_start:row_stop, column_start:column_stop]`

- The first range selects rows.
- The second range selects columns.
- The starting index is included.
- The stopping index is excluded.

### Examples

- `arr[:2, :]` – Selects the first two rows and all columns.
- `arr[:, 1:]` – Selects all rows and columns from index 1 onwards.
- `arr[:, 0]` – Selects the first column.

## 6. Updating Array Elements

**Definition:** Updating an array means changing the value of one or more existing elements using their index or slice.

### Updating a single element

`arr[1] = 100`

Changes the element at index 1 to 100.

### Updating a 2D array element

`arr[1, 2] = 99`

Changes the element at the second row and third column to 99.

### Updating multiple elements

`arr[1:4] = 0`

Replaces the elements at indexes 1, 2 and 3 with zero.




# 3: Array Operations and Mathematical Functions

## 1. Arithmetic Operations

NumPy allows us to perform arithmetic operations directly on array elements.

Common arithmetic operators:

| Operator | Operation | Example |
|---|---|---|
| `+` | Addition | `arr + 5` |
| `-` | Subtraction | `arr - 5` |
| `*` | Multiplication | `arr * 2` |
| `/` | Division | `arr / 2` |
| `%` | Modulus (remainder) | `arr % 3` |
| `**` | Exponentiation | `arr ** 2` |

These operations are performed element-wise.

## 2. Operations Between Two Arrays

NumPy allows arithmetic operations between two arrays.

Example:

```python
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

The operations are performed between corresponding elements.

## 3. Comparison Operations

Comparison operators compare array elements and return Boolean values (`True` or `False`).

| Operator | Meaning |
|---|---|
| `>` | Greater than |
| `<` | Less than |
| `==` | Equal to |
| `!=` | Not equal to |
| `>=` | Greater than or equal to |
| `<=` | Less than or equal to |

Example:

```python
arr = np.array([10, 20, 30, 40])

print(arr > 20)
```

Output:

```text
[False False True True]
```

## 4. Aggregate Functions

Aggregate functions perform calculations on array elements and return a single value.

| Function | Description |
|---|---|
| `np.sum()` | Calculates the sum |
| `np.mean()` | Calculates the average |
| `np.median()` | Finds the median |
| `np.min()` | Finds the minimum value |
| `np.max()` | Finds the maximum value |

Example:

```python
arr = np.array([10, 20, 30, 40, 50])

print(np.sum(arr))
print(np.mean(arr))
print(np.median(arr))
print(np.min(arr))
print(np.max(arr))
```

## 5. Statistical Functions

NumPy provides statistical functions to understand numerical data.

- `np.std()` – Calculates standard deviation. It measures how spread out the values are from the mean.
- `np.var()` – Calculates variance, which is the average squared deviation from the mean.

Relationship:

Variance = (Standard Deviation)²

These functions are useful in statistical analysis and machine learning.

## 6. Boolean Filtering

Boolean filtering is used to select array elements that satisfy a given condition.

Example:

```python
arr = np.array([10, 20, 30, 40, 50])

result = arr[arr > 25]

print(result)
```

Output:

```text
[30 40 50]
```

Only elements satisfying the condition are selected.

##  4: Reshaping and Broadcasting

### 1. Reshape
`reshape()` changes the shape of an array without changing its elements.

- The total number of elements must remain the same.

### 2. Flatten and Ravel
Both convert a multidimensional array into a 1D array.

- `flatten()` returns a copy.
- `ravel()` returns a view when possible.

### 3. Concatenate
`np.concatenate()` joins two or more arrays.

- `axis=0`: joins vertically (rows).
- `axis=1`: joins horizontally (columns).

### 4. Stacking
- `np.vstack()`: stacks arrays vertically.
- `np.hstack()`: stacks arrays horizontally.

### 5. Broadcasting
Broadcasting allows NumPy to perform operations on arrays with compatible but different shapes.

**Application:** Simplifies mathematical operations on arrays of different shapes.

---

## 5. Random Numbers

### 1. Random Module
`np.random` is used to generate random numbers and arrays.

### 2. Random Decimals
`np.random.random()` generates random decimal values between 0 (inclusive) and 1 (exclusive).

### 3. Random Integers
`np.random.randint()` generates random integers within a specified range. The ending value is excluded.

### 4. Random Generator
`np.random.default_rng()` creates a random number generator.

### 5. Random Seed
A seed helps reproduce the same sequence of random numbers.

**Application:** Random numbers are useful for simulations, sample datasets, testing and machine learning experiments.



