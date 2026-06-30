import numpy as np

# 1. Create an array of numbers from 1 to 10
arr = np.arange(1, 11)
print("Original Array:", arr)

# 2. Add 10 to each element
arr_added = arr + 10
print("After Adding 10:", arr_added)

# 3. Find sum, max, and min
print("Sum:", np.sum(arr_added))
print("Maximum:", np.max(arr_added))
print("Minimum:", np.min(arr_added))

# 4. Print the array in reverse order
print("Reversed Array:", np.flip(arr))