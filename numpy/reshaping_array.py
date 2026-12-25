# Reshaping arrays

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

print("Original:", arr)

new_arr = arr.reshape(2, 3)

print("Reshaped:")
print(new_arr)

print("New shape:", new_arr.shape)

# Flatten and Ravel

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

flat = arr.flatten()
rav = arr.ravel()

print("Flatten:", flat)
print("Ravel:", rav)

# Concatenating arrays


a = np.array([[1, 2],
              [3, 4]])

b = np.array([[5, 6],
              [7, 8]])

result = np.concatenate((a, b), axis=0)

print(result)

result = np.concatenate((a, b), axis=1)
print(result)

#vstack()

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = np.vstack((a, b))
print(result)

#hstack()

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = np.hstack((a, b))
print(result)

#broadcasting
#operations with array of different dimensions

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

row = np.array([10, 20, 30])

print(arr + row)