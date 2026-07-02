# 1. Import Libraries and Load CSV Files

import pandas as pd

# Load Csv File
df=pd.read_csv("Sales_Data_2025.csv")
print(df)


# Show single column
print(df["Customer Name"].head(10))

print(df[["Customer Name", "City","Price/Unit"]].head())

# Showing Rows
print(df.iloc[0])
print(df.iloc[10:15])


# Access data using condition

delhi_orders=df[df["City"]=="Delhi"]
print(delhi_orders.head())


print(df.head(20))

# Orders where the Quantity is >= 3
big_orders= df[df["Quantity"]>=5]

print("\n Filtered Record")
print(big_orders.head(20))

