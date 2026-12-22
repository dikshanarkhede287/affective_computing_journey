
import numpy as np

# 1. Array Indexing

arr = np.array([10, 20, 30, 40, 50])

print("First Element:", arr[0])
print("Third Element:", arr[2])


# 2. Negative Indexing

print("Last Element:", arr[-1])
print("Second Last Element:", arr[-2])


# 3. Array Slicing

arr = np.array([10, 20, 30, 40, 50, 60])

print("First Three:", arr[:3])
print("From Index 2:", arr[2:])
print("Every Second Element:", arr[::2])
print("Selected Elements:", arr[1:5:2])


# 4. 2D Array Indexing

arr2 = np.array([[10, 20, 30],
                 [40, 50, 60],
                 [70, 80, 90]])

print("Specific Element:", arr2[1, 2])
print("First Row:", arr2[0])
print("Second Column:", arr2[:, 1])


# 5. 2D Array Slicing

print("First Two Rows:\n", arr2[:2, :])
print("Last Two Columns:\n", arr2[:, 1:])


# 6. Updating Array Elements

arr3 = np.array([10, 20, 30, 40, 50])

arr3[1] = 100
print("Updated Array:", arr3)

arr3[1:4] = 0
print("After Slicing Update:", arr3)
