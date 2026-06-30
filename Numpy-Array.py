#Create 1D Array

import numpy as np


arr=np.array([1,2,3,4,5])
print("Numpy Array :", arr)

#Comparing python list vs Numpy array

import time

# Python List
list1 = [i for i in range(1,1000)]  # Create number from 1 to 9999
start=time.time()                   # Start Time record
list_sum=[x+5 for x in list1]       # Adding 5 to each number
end=time.time()                     # End time record
print("Pythobn List Time : ",end-start)

# Numpy Array
arr1 = np.arange(1, 1000)   # Create number from 1 to 9999
start=time.time()
arr1_sum = arr1+5
end=time.time() 
print("Numpy array time: ", end-start)