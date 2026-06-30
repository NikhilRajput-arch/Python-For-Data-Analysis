import numpy as np

# 1. Create array
arr = np.arange(50, 95, 5)
print("Original Array:", arr)

# 2. Reshape into 2x5
arr_2d = arr.reshape(3, 3)
print("2D Array:\n", arr_2d)

# 3. Mean, Max, Min
print("Mean:", np.mean(arr_2d))
print("Max:", np.max(arr_2d))
print("Min:", np.min(arr_2d))

# 4. Multiply by 2
print("Multiplied Array:\n", arr_2d * 2)