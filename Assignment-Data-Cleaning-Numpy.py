import numpy as np

marks = np.array([40, 55, np.nan, 75, 90, 200, 60, 55, 40])
print("Marks : ", marks)

# Step 2: Replace NaN with mean
marks = np.where(np.isnan(marks), np.nanmean(marks), marks)
print("Mean  : ", marks)

# Step 3: Remove outliers
mean = np.mean(marks)
std_dev = np.std(marks)
marks = marks[(marks >= mean - 2*std_dev) & (marks <= mean + 2*std_dev)]
print("Remove Outliers : ", marks)

# Step 4: Remove duplicates
marks = np.unique(marks)

print("Cleaned Marks:", marks)