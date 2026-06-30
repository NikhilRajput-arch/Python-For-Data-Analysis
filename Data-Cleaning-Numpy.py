# Handling Missing Values

import numpy as np

data = np.array([10,20,np.nan,40,50])
print("Original data :\n", data)

# Check for missing value 

print("Missing value :\n", np.isnan(data))

# How to replace it with 0

cleaned_data = np.nan_to_num(data, nan=0)
print("Cleaned_data:\n", cleaned_data)

# Replace nan with mean of available values

mean_value = np.nanmean(data)

data_filled = np.where(np.isnan(data),mean_value,data)
print("Data with nan replace by mean :\n", data_filled)

# Removing Outliers 

sales = np.array([100,275,678,543,854,5000000])
mean = np.mean(sales)
std_dev = np.std(sales)

lower_limit = mean -2*std_dev
upper_limit = mean +2*std_dev

cleaned_sales = sales[(sales>=lower_limit)&(sales<=upper_limit)]
print("Cleaned sales : ", cleaned_sales)

print("Lower limit : ", lower_limit)
print("Upper limit : ", upper_limit)
print("Standrd Deviation : ", std_dev)

# Step 3 : Replacing Value

data1=np.array([1,2,3,4,2,5,2])

#Replace all 2s with 20
data1[data1==2]=20
print("updated data",data1)

# Step : 4 Remove Duplicates

unique_data1=np.unique(data1)
print("Unique Values",unique_data1)

