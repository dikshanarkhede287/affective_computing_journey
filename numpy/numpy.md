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

