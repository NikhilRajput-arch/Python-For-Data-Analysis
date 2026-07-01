import pandas as pd

data = [67,87,76,98,76,65]
students = ["Ankit","Champak","Satish","Ramu","Kanjar",'Lallu']

marks = pd.Series(data, index=students)
print("Marks :")
print(marks)

# Accessing Elements in series

# By Index
print("\n Marks of Neha :", marks["Neha"])
print("\n Marks of Neha :", marks[3])

#By Slicing
print("First 3 Students")
print(marks[0:5:2])


# Series Operations
# Arthmetic Operations
print(marks+5)
print(marks*2)


#Statistical Operations
print("Max:", marks.max())
print("Min:", marks.min())
print("Sum:", marks.sum())
print("Mean:", marks.mean())

#Filterning Data
print(marks[marks>85])

#Handling Missing Data

data1={"Amit":85,"Riya":90,"Sam":None, "Neha":97}
series1=pd.Series(data1)

print(series1.isnull())         # Check Missing Values
print(series1.notnull())        # Check Valid Values
print(series1.fillna(0))        # Replace Missing with 0