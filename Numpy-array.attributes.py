import numpy as np

# Array Attributes

arr = np.arange(1,19).reshape(9,2)
print("\n Reshape array : \n", arr)

print("Shape : ", arr.shape)

print("Size : ", arr.size)

print("Data type : ", arr.dtype)

print("Dimension  : ", arr.ndim)

# Basic Operations

arr1 = np.array([10,20,30,40])

print("Add 5", arr1+5)
print("Multiply by 5", arr1*5)
print("squar", arr1**3)