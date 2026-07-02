# 1. Import Libraries and Load CSV Files

import pandas as pd

# Load Csv File
df=pd.read_csv("Sales_Data_2025.csv")
print(df)

# Sorting Data

sorted_data=df.sort_values(by="Quantity", ascending=True)
print(sorted_data.head())

# Sor Multiple Columns
multi_sort=df.sort_values(by=["City", "Price/Unit"], ascending=False)
print(multi_sort.head(50))



print("Shape :",df.shape)

df["Total_Amount"] = df["Quantity"] * df["Price/Unit"]
print(df.head())
print("Shape :",df.shape)

# Add Discout column
df["Discount"] = df["Total_Amount"] * 0.10
print(df.head())
print("Shape :",df.shape)

df["Final_Amount"]= df["Total_Amount"]-df["Discount"]
print(df.head())
print("Shape :",df.shape)