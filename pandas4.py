#>>>>>>>>>>>>>>>>>>1️⃣1️⃣ Data Transformation
#Changing data from one format/value to another.
# 👉 Used when:
# Cleaning data
# Updating values
# Feature engineering (ML)
# Formatting columns

# 🔸 1. apply() :Applies a function to each value in a Series (column) or row/column in DataFrame.
import pandas as pd
df=pd.DataFrame({
    "name":["a","b","c"],
    "salary":[10000,20000,30000]
})
df["salary"]=df["salary"].apply(lambda x : x+10000)
print(df)

#🔸 2. map() : used to map or replace values in a single column(series)
df["name"]=df["name"].map({"a":"ranjitha","b":"naveen","c":"prakash"})
print(df)

# 🔸 3. applymap() : Applies function to every element in entire DataFrame
df2=pd.DataFrame({
    "a":[1,2],
    "b":[3,4]
})
df2=df2.apply(lambda x:x*10)
print(df2)

#🔸 4. lambda functions : Anonymous (small inline function)
df["salary"]=df["salary"].apply(lambda x :x*2)
square = lambda x: x * x
print(square(5))


#>>>>>>>>>>>>>>>>>>>>>1️⃣2️⃣ Merging and Joining Data

import pandas as pd
df1 = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["A", "B", "C"]
})

df2 = pd.DataFrame({
    "id": [2, 3, 4],
    "salary": [20000, 30000, 40000]
})
print(pd.merge(df1, df2, on="id", how="inner"))

#🔹 2. Left Join : 
result=pd.merge(df1,df2,on="id",how="left")
print(result)


#🔹 3. Right Join :
result=pd.merge(df1,df2,on="id",how="right")
print(result)

#🔹 4. Outer Join
result=pd.merge(df1,df2,on="id",how="outer")
print(result)

#🔸 join(): Join based on index
# df1.join(df2)

#🔸 concat() :stack data
result=pd.concat([df1,df2])  #row wise
print(result)


result=pd.concat([df1,df2],axis=1) # column wise
print(result)

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>1️⃣3️⃣ Reshaping Data
#Changing structure (rows ↔ columns)

#🔸 1. pivot(): Changing structure (rows ↔ columns)
#👉 pivot() works only if no duplicate combinations
import pandas as pd

df = pd.DataFrame({
    "day": ["Mon", "Mon", "Tue"],
    "product": ["A", "B", "A"],
    "sales": [10, 20, 30]
})

result = df.pivot(index="day", columns="product", values="sales")
print(result)

result=df.pivot(index="sales",columns="day",values="product")
print(result)

#🔸 2. pivot_table() :pivot handles duplicates using aggregation

df = pd.DataFrame({
    "day": ["Mon", "Mon", "Mon"],
    "product": ["A", "A", "B"],
    "sales": [10, 20, 30]
})
print(df)

result = df.pivot_table(values="sales", index="product", aggfunc="sum")
print(result)

#🔸 3. melt() : convert wide to long format

df = pd.DataFrame({
    "day": ["Mon", "Mon", "Mon"],
    "product": ["A", "A", "B"],
    "sales": [10, 20, 30]
})
result=pd.melt(df)
print(result)

#🔸 4. stack():Converts columns → rows (with multi-index)
result=df.stack()
print(result)

#🔸 5. unstack() :reverse to stack

result=df.stack().unstack()
print(result)


#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>1️⃣4️⃣ Value Analysis
#value analysis is used to analyse categorical data (text data) by counting and 
# understanding the different values in a column

import pandas as pd
df=pd.DataFrame({
    "city":["banglore","mysore","manglore","manglore","banglore"],
})
print(df["city"].value_counts())
print(df["city"].unique())
print(df["city"].nunique())

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>1️⃣5️⃣ Feature Engineering (ML Level)
# feature of engineering means creating new useful (features) from the existing data to improve ml models performance

import pandas as pd
df=pd.DataFrame({
    "maths":[100,200,300,400 ],
    "science":[100,200,300,400]
})
df["total"]=df["maths"]+df["science"]
df["average"]=df["total"]/2
print(df)

#2️⃣ Mathematical Transformations : Apply math operations to make data more meaningful

import pandas as pd
df=pd.DataFrame({
    "maths":[100,200,300,400 ],
    "science":[100,200,300,400]
})
df["log_math"]=df["maths"]** 0.5 #(square root)
df["scaled"]=df["maths"]/100 #scaling
print(df)

#3️⃣ Date-Time Features 
#extract useful info from date and columns

df=pd.DataFrame({
    "date":["2024-01-15","2024-02-20","2024-03-10"]
})

df["date"]=pd.to_datetime(df["date"])

df["year"]=df["date"].dt.year
df["month"]=df["date"].dt.month
df["date"]=df["date"].dt.day

print(df)

#4️⃣ String Features :Extract useful info from text columns

df = pd.DataFrame({
    "name": ["ranjitha rp", "naveen kumar", "anil k"]
})
df["first_name"]=df["name"].str.split().str[0]
df["name_length"]=df["name"].str.len()
print(df)

















































