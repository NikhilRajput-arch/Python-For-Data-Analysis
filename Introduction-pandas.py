# Pandas Series 

import pandas as pd

data = [10,20,30,40,50,60,70,80,90,100]
series = pd.Series(data)

print("Print Series : ")
print(series)

# Pandas DataFrame

data1 = {

        "NAME" : ["Ankit","Champak","Satish","Ramu","Kanjar"],
        "AGE"  : [36,56,23,43,29],
        "CITY" : ["Bengaluru","Kullu","Manali","Lal Ganj","Kiratpur"]
 
}

df = pd.DataFrame(data1)

print("Data Frame : ")
print(df)