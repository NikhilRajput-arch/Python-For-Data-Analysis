1# Importing a CSV File

import pandas as pd
df = pd.read_csv("Cleaned_Dataset_SQL.csv")
print(df.head())

2# Importing a CSV File

df_excel = pd.read_excel("Cleaned_Dataset.xlsx")
print(df_excel.head())

# 3. Importing Json File

df_json = pd.read_json("employee_data.json")
print(df_json.head())   # Display first 5 rows