                              #1) DATA STRUCTURE
# [ 1) series  2) dataframe  3) index ]


                                  #1)series : they working with one column of data(1D labeled array in pandas)
#(index-label of the data / value-actual data)


#creating the series
import pandas as pd
data=[10,2,3,3,4,5]
s=pd.Series(data)
print(s)

array=[1,2,3,4,5,6,7]
p=pd.Series(array)
print(p)

#custom index : instead of defult 0123 index we set our own index
data=[1,2,3]
s=pd.Series(data,index=["num1","num2","num3"])
print(s)

data=[1,2,3]
s=pd.Series(data,index=["a","b","c"])
print(s)


# accessing the value from the series: by using index/label
data=[1,2,3,4,5,6,7,8,9]
s=pd.Series(data)
print(s[5])
print(s[7])
print(s[:7]) #by defult index

data=[1,2,3]
s=pd.Series(data,index=["num1","num2","num3"])
print(s["num2"]) # by custom index

#by arithmatic operators:series support vectorized math operations
# eg: series+series ,series+number ,series*number
#series + number
s=pd.Series([10,20,30])
result=s+5
print(result)

#series + series
s=pd.Series([10,20,30])
p=pd.Series([10,20,30])
result=s+p
print(result)

#converting the series to list/numpy array
#1)series >> list(to_list)
s=pd.Series([1,2,3,4,5])
l=s.to_list()
print(l)
print(type(l))

#2)series >> numpyarrays
s=pd.Series([1,2,3,4,5])
l=s.to_numpy()
print(l)
print(type(l))
#or
arr=s.values
print(arr)
print(type(arr))

                                               #2) data frames
#data frames is a 2D  labeled data structure:nd similar to table in sql or excel
# it contains>>.....>> rows/columns/index/column names

# creating dataframe from dictionary : a dictonary is key values pair 
# where keys==column names     values==column data

import pandas as pd
data={
    "name":["ranjitha","samruddi","johmy"],
    "age":[20,40,50],
    "marks":[100,40,10]
}
df=pd.DataFrame(data)
print(df)
print(type(df))


import pandas as pd
data={
    "name":["ranjitha","naveen","prakash"],
    "role":["daughter","son","dad"],
    "age":[19,14,54]
}
df=pd.DataFrame(data,index=["1","2","3"])
print(df)

#creating dataframe from list : each inner row represents the inner row
import pandas as pd
data=[
    ["naveen",22,100],
    ["karthi",21,67],
    ["ranjitha",56,299]
]
df=pd.DataFrame(data,columns=["names","age","marks"],index=["1","2","3"])
print(df)

import pandas as pd
info=[
    ["ranjitha"," o+ve","lowgrades"],
    ["naveen"," a+ve","highgrades"],
    ["usha"," a-ve","middlegrades"]
]
df=pd.DataFrame(data,columns=["name ","bloodgroup ","grades "],index=["1","2","3"])
print(df)

#creating a dataframe from numpy arrays :data is stored in the form of numpy arrays
import pandas as pd
import numpy as np

data=np.array([
    ["ranjitha"," o+ve","lowgrades"],
    ["naveen"," a+ve","highgrades"],
    ["usha"," a-ve","midlegrades"]
    ])
df=pd.DataFrame(data,columns=["name ","bloodgroup ","grades "],index=["1","2","3"])
print(df)

import pandas as pd
import numpy as np
info=np.array([
    ["ranjitha",22,200],
    ["naveen",34,455],
    ["ravi",233,459]
])
df=pd.DataFrame(info,columns=["name","rollnum","graces"],index=["1","2","3"])
print(df)

#[COLUMN ACCESS]accessing the element from the column of the data

import pandas as pd
import numpy as np
info=np.array([
    ["ranjitha",22,200],
    ["naveen",34,455],
    ["ravi",233,459]
])
df=pd.DataFrame(info,columns=["name","rollnum","graces"],index=["1","2","3"])
print(df)
print(df["rollnum"])
print(df["name"])
print(df[["name","graces"]]) # NOTE: when u are accessing the multiple index of data from the dataframe use 2D array

#ROWS access >>> 1) loc [label based] >>>> 2)iloc[index based]

#1)loc/index
import pandas as pd
data={
    "name":["ranjitha","samruddi","johmy"],
    "age":[20,40,50],
    "marks":[100,40,10]
}
df=pd.DataFrame(data,index=["2","3","4"])
print(df)
#print(df.loc[[1,2]])
# print(df.loc[0])
# print(df.loc[2])
print(df.loc["2"]) # if give a custom index element as to access from custom index,if there is no
#custom index imported so use the defult index

#2) iloc based[based on the index ]
import pandas as pd
data={
    "name":["ranjitha","samruddi","johmy"],
    "age":[20,40,50],
    "marks":[100,40,10]
}
df=pd.DataFrame(data,index=["2","3","4"])
print(df)
print(df.iloc[0]) #its does not realy on the custom index ,whatever the original index there as defult like 0,1,2,... it gives that
print(df.iloc[1])

                            #Index in pandas
#index is the row labeled of dataframe 
#1)defult index
import pandas as pd
arr=pd.Series([1,2,3,4,5,6,7])
print(arr[0])

import pandas as pd
data=[1,2,3,4,5,6,7,]
df=pd.Series(data)
print(df)
print(df[5])


#2) custom index : we can set our own index
import pandas as pd
data=[1,2,3]
df=pd.Series(data,index=["one","two","three"])
print(df)
print(df["two"])


#3) reset index(): removes the current index and replace the defult index
import pandas as pd
data=[1,2,3]
df=pd.Series(data,index=["one","two","three"])
print(df)
df=df.reset_index()
print(df)


#4) set index():convert the existing column into index 
import pandas as pd
data={
    "name":["ranjitha","samruddi","johmy"],
    "age":[20,40,50],
    "marks":[100,40,10]
}
df=pd.DataFrame(data)
print(df)

df=df.set_index("age")
print(df)
df=df.set_index("name")
print(df)

                #2) DATA INPUT/OUTPUT [READING THE DATASET]
#means loading the data from the existing file into a dataframe saving processed data back into files
#In Machine Learning projects, datasets usually come from:

# CSV files
# Excel files
# JSON files
# Databases

# Example workflow in ML:

# Dataset file → Pandas DataFrame → Data Cleaning → ML Model

#1) raed_csv() : read the predefined csv data and load into pandas dataframe
#  CSV() [comma separated values]: is the most common dataset format in dataframe
# Example CSV file:

# Name,Age,Marks
# Ram,21,85
# Sam,22,90
# Tom,23,88

# [SYNTAX : pd.read_csv("filename.csv")]

import pandas as pd
df = pd.read_csv(r"C:\Users\KSEAB\OneDrive\Desktop\cs corner\api\numpy\pandas\students.csv")
print(df)

#2) read excel file :(.xlsx)
# [SYNTAX: pd.read_excel("filename/relativepath.xlsx")]

import pandas as pd
df=pd.read_excel(r"C:\Users\KSEAB\OneDrive\Desktop\cs corner\api\numpy\pandas\students.xlsx",engine="openpyxl")
print(df)

#3)read_json() file
# JSON format is common in:

# APIs
# Web data
# Machine learning pipelines
# Example JSON file:

# [
#  {"Name":"Ram","Age":21},
#  {"Name":"Sam","Age":22}
# ]

# [syntax: pd.read_json("file.json")]
# Example Code
import pandas as pd

df = pd.read_json("data.json")

print(df)

#4️⃣ read_sql()
# Meaning

# read_sql() loads data from SQL databases into Pandas.

# Used when dataset is stored in databases like:

# MySQL
# PostgreSQL
# SQLite
# Syntax
# [syntax:pd.read_sql(query, connection)]
# Example Code
import pandas as pd
import sqlite3

conn = sqlite3.connect("database.db")

df = pd.read_sql("SELECT * FROM students", conn)

print(df)

# 5️⃣ to_csv()
# Meaning

# to_csv() saves a DataFrame into a CSV file.

# Used after:

# data cleaning
# feature engineering
# preprocessing
# Syntax
df.to_csv("filename.csv")
# Example Code
df.to_csv("cleaned_data.csv")


# 6️⃣ to_excel()
# Meaning

# Saves DataFrame as an Excel file.

# Syntax
df.to_excel("file.xlsx")
# Example
df.to_excel("students.xlsx")

# 7️⃣ to_json()
# Meaning

# Converts DataFrame into JSON format.

# Used in:

# APIs
# Web applications
# ML pipelines
# Syntax
df.to_json("file.json")
# Example
df.to_json("students.json")

# important parameters
#1) index=false : prevent the storage of index values in output
# Example
df.to_csv("data.csv", index=False)
# Without index=False
# ,index,Name,Age
# 0,Ram,21
# 1,Sam,22

# With index=False
# Name,Age
# Ram,21
# Sam,22

#2) header : controls the column names when reading files
# Example
df = pd.read_csv("data.csv", header=0)

# Explanation

# header=0 → first row is column names

# Example if file has no headers

df = pd.read_csv("data.csv", header=None)


#3)deliminator :specific separator usedin file
# 3️⃣ delimiter
# Meaning

# Specifies separator used in file.

# CSV uses comma:

# Name,Age,Marks

# But sometimes files use:

# Name|Age|Marks
# Example
df = pd.read_csv("data.csv", delimiter="|")

# Explanation

# | → column separator

# 4️⃣ encoding
# Meaning

# Encoding defines character format of the file.

# Example encodings:

# utf-8
# latin-1
# ascii

# Used when files contain special characters.

# Example
df = pd.read_csv("data.csv", encoding="utf-8")


