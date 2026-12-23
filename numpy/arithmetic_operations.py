
import numpy as np

# NumPy Arithmetic Operations

arr = np.array([10, 20, 30, 40])

# Addition
print("Addition:", arr + 5)

# Subtraction
print("Subtraction:", arr - 5)

# Multiplication
print("Multiplication:", arr * 2)

# Division
print("Division:", arr / 2)

# Modulus
print("Modulus:", arr % 3)

# Exponentiation
print("Square:", arr ** 2)

# Operations between two arrays

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# Comparison operations

arr = np.array([10, 20, 30, 40, 50])

print("Greater than 25:", arr > 25)
print("Less than 30:", arr < 30)
print("Equal to 20:", arr == 20)
print("Not equal to 20:", arr != 20)
print("Greater than or equal to 30:", arr >= 30)
print("Less than or equal to 30:", arr <= 30)

# Aggregate functions

arr = np.array([10, 20, 30, 40, 50])

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Minimum:", np.min(arr))
print("Maximum:", np.max(arr))

# Statistical functions

print("Standard Deviation:", np.std(arr))
print("Variance:", np.var(arr))

#boolean filtering

arr = np.array([10, 20, 30, 40, 50])

result = arr[arr > 25]

print(result)