# 1. Import Libraries and Load CSV Files

import pandas as pd

# Load Csv File
df=pd.read_csv("Sales_Data_2025.csv")
# print(df)

# print(df.head())

# Change Customer name of Order Number : 1261
df.loc[df["Order Number"]==1261, "Customer Name"] = "R.Sharma"
print(df.head())

# Update multiple columns
df.loc[df["Product"]=="Laptop",["Category","Price/Unit"]]=["Accessories",70000]
print(df.head(50))

# Show Specific Rows
# Delete Rows
df=df[df["Quantity"]>=4]
print(df.head(50))
print(df.shape)

# Delete Columns

df=df.drop("Quantity", axis=1)
print(df.shape)
print(df.head()) 