# 1. Checking Array Properties

import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:\n", arr)
print("Shape:", arr.shape)        # (rows, columns)
print("Dimensions:", arr.ndim)    # number of dimensions
print("Data Type:", arr.dtype)    # type of data (int, float, etc.)
print("Size:", arr.size)          # total number of elements
print("Item Size:", arr.itemsize) # size of each element in bytes


# 2.Reshaping Arrays
arr = np.arange(1, 13)  
reshaped = arr.reshape(3, 4)  # reshape to 3 rows, 4 columns
print("Reshaped Array:\n", reshaped)


# 3.Flattening Arrays
flat = reshaped.flatten()
print("Flattened Array:", flat)


# 4.Array Statistics 
data = np.array([10, 20, 30, 40, 50])

print("Sum:", data.sum())
print("Mean:", data.mean())
print("Standard Deviation:", data.std())
print("Minimum:", data.min())
print("Maximum:", data.max())

# 5.Transpose of Arrays
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Original:\n", matrix)
print("Transpose:\n", matrix.T)