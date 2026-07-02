# 1. Import Libraries and Load CSV Files

import pandas as pd

# Load Csv File
df=pd.read_csv("Sales_Data_2025.csv")
print(df)

# Adding Columns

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

# Grouping

#Total Sales by Region
region_sales=df.groupby("Region")["Total_Amount"].sum()
print(region_sales)

region_Orders=df.groupby("Region")["Quantity"].sum()
print(region_Orders)

Category_avg=df.groupby("Category")["Quantity"].mean()
print(Category_avg)



# Export Filtered Data
# Delhi City Data
delhi_data=df[df["City"]=="Delhi"]
delhi_data.to_csv("Delhi_Orders.csv", index=False)

print(df.head())

# Save Updated data

df.to_csv("Updated_Sales_Data.csv", index=False)
print("Updated file saved Successfully!")