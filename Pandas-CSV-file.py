# 1. Import Libraries and Load CSV Files

import pandas as pd

# Load Csv File
df=pd.read_csv("Sales_Data_2025.csv")


# Dispaly Top/Bottom Records
print(df.head())
print(df.tail())
print(df)

# Basic Information

# Total rows and column
print("Shape :",df.shape)
print(df.columns)
print(df.info())

# Stats
print(df.describe())
