import numpy as np
# Basic Indexing

arr = np.array([10,20,30,40,50,60,70])

print("First element : ", arr[0])
print("Second element : ", arr[1])

# Step 2 Slicing

print("First three element : ", arr[0:3])
print("First From 2nd element to end : ", arr[2:])
print("Element from 1 untill 2 no. gap : ", arr[1::2])

# Step 3 Indexing in 2D arrays 

matrix = np.array([[10,20,30],[40,50,60],[70,80,90]])
print("Matrix :\n", matrix)

print("Element at row1 and col2 :\n", matrix[1,0])
print("First Row :\n", matrix[0,:])
print("First Column :\n", matrix[:,0])

# Stpe4 : Boolean Indexing (Filtering)

sales = np.array([1000,25000,40000,60000,150000])

#Filter values greater than 50,000

high_sales=sales[sales>50000]
print("High Sales : ", high_sales)

#Filter values less than or equal to 40,000

low_sales=sales[sales<=40000]
print("High Sales : ", low_sales)

# Stpe4 : Boolean Indexing (Filtering)

sales = np.array([1000,25000,40000,60000,150000])

#Filter values greater than 50,000

high_sales=sales[sales>50000]
print("High Sales : ", high_sales)

#Filter values less than or equal to 40,000

low_sales=sales[sales<=40000]
print("High Sales : ", low_sales)

# Step 5 : Multiple Conditions

marks= np.array([35,60,75,90,25,80])

#Students obtained (>=70) adn less tha 80 then Grade A

grade = marks[(marks>=70)&(marks<80)]
print("Students between 70 and 80 :", grade)


age= np.array([35,17,60,75,16,90,25,80])

member = marks[(marks>=18)&(marks<50)]
print("Students between 70 and 80 :", member)

# & And
# | Or
# ~ Not

# Step 6 : Real world Example (Filtering Sales Data)

sales1 = np.array([12000,55000,30000,70000,15000,90000])

#Mid- Range sales
mid_sales=sales1[(sales1>=20000)&(sales1<=70000)]
print("Mid-range Sales", mid_sales)