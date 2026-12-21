# Introduction to NumPy , it is open source python liberary
#it uses static arrangement while allocating memory 


import numpy as np

# Creating a Python list
python_list = [10, 20, 30, 40]

# Creating a NumPy array
numpy_array = np.array([10, 20, 30, 40])

print("Python List:", python_list)
print("NumPy Array:", numpy_array)

# Multiplying elements by 2
print("List:", [x * 2 for x in python_list])
print("Array:", numpy_array * 2)


# 2. Creating NumPy Arrays

# Creating an array from a list
arr = np.array([10, 20, 30, 40])
print("Normal Array:", arr)

# Array of zeros
zeros = np.zeros(5)
print("Zeros Array:", zeros)

# Array of ones
ones = np.ones(4)
print("Ones Array:", ones)

# Creating a 2D array
two_d = np.array([[1, 2, 3],
                  [4, 5, 6]])
print("2D Array:\n", two_d)

# Using arange()
numbers = np.arange(1, 10, 2)
print("Arange:", numbers)
# 1- starting element , 10-end (till this no) , 2-jump by 2 numbers

# Using linspace()
values = np.linspace(0, 10, 5)
print("Linspace:", values)
#from 0 to 10 , divide it into 5 numbers which will have equal distance between them



# 3. NumPy Array Properties

arr = np.array([[10, 20, 30],
                [40, 50, 60]])

# Number of dimensions
print("Dimensions:", arr.ndim)

# Shape of array
print("Shape:", arr.shape)

# Total number of elements
print("Total Elements:", arr.size)

# Data type of elements
print("Data Type:", arr.dtype)