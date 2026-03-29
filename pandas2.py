#3️⃣ Data Inspection (Understanding Dataset): to know how was the dataset was 

#1️⃣ head(): it desplays the first 5 rows of a dtaset:to see quickly how exactly the dataset looks

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.head())

#2️⃣ tail() :it displays the last 5 rows of the dataset

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.tail())

#3️⃣ shape: it tells about the number of rows and numberof columns
#it helps to know about the size of the dataset

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.shape)

#4️⃣ columns : it shows the names of all the columns in the dataset

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.columns)

#5️⃣ dtypes : dtypes shows data type of the column

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.dtypes)

#6️⃣ info() : info() gives complete dataset summary

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.info())

#7️⃣ describe() : give a statistical data of numerical columns

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.describe())

#8️⃣ sample() :returns random row from the dataset

import pandas as pd
data={
    "name":["ranjitha","usha","kiran","shashank","divya","neha","arjuna","asha"],
    "age":[19,22,45,67,78,56,34,12],
    "marks":[234,345,456,567,890,123,234,456]
}
df=pd.DataFrame(data)
print(df.sample(3)) #here number represents the number of random rows


                     #4️⃣ Data Selection / Indexing in Pandas
#1️⃣ Column Selection : Column selection means extracting one or more columns from a dataset.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df["name"]) # accesing a single column
print(df["age"])
print(df["marks"])
print(df["city"])

print(df[["name","age","marks"]]) #accessing the multiple columns [[should be there]]

# 2️⃣ Row Selection : Row selection means extracting specific rows from dataset.
#loc[](Label Based Selection) : loc selects rows using index labels and column names.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df.loc[2,"age"])
print(df.loc[4,"marks"])

#iloc[] :(Position Based Selection) : iloc selects rows using integer position.
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df.iloc[2,3])
print(df.iloc[2,2])
print(df.iloc[3,3])

# 3️⃣ Index Based Selection : This means selecting data using row and column index numbers.
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df.iloc[6,2]) 
print(df.iloc[1,2])
print(df.iloc[3,2])

# 4️⃣ Slicing :Slicing means selecting a range of rows or columns.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[1:4]) #only row included all columns will print
print(df[2:6])

#5️⃣ Boolean Indexing :Boolean indexing means filtering data based on conditions.
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[df["marks"]>500])
print(df[df["age"]<67])

#6️⃣ Selecting Rows : 
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df.iloc[1:4])

#7️⃣ Selecting Columns :
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df["marks"])

                       #5️⃣ Filtering Data
#1️⃣ Boolean Conditions :A Boolean condition checks whether a condition is True or False.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[df["marks"]>25])

#2️⃣ Multiple Conditions :Sometimes we filter using more than one condition.
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[(df["marks"]>25) & (df["age"]>25)])

#3️⃣ & (AND):& means both conditions must be true.
#print(df[(df["Age"] > 25) & (df["City"] == "Mumbai")])
#4️⃣ | (OR):| means at least one condition must be true.
#print(df[(df["Age"] < 23) | (df["Marks"] > 90)])

#Meaning

#5️⃣isin() :checks if values belong to a specific list of values.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[df["age"].isin([12,34])])

#6️⃣ between() :between() checks whether values lie within a range.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df[df["age"].between(18,67)])
print(df[df["marks"].between(100,400)])

#7️⃣ query() :query() allows filtering using SQL-like expressions.

import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,123,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)
print(df.query("marks>25"))

 #>>>>>>>>>>>>>>>>>>>>>>>>>6️⃣ Handling Missing Data
#missing data means value that are not available in the dataset[NaN or None]
import pandas as pd
data={
    "name":["ranjitha",'naveen',"prakash","nagas","usha","sam","vaish"],
    "age":[12,34,56,78,23,56,57],
    "marks":[345,456,567,890,195,234,456],
    "city":["Delhi","Mumbai","Bangalore","Chennai","Hyderabad","shira","uk"]
}
df=pd.DataFrame(data)

#1️⃣ isnull() : checks which values are missing 
print(df.isnull()) #true >> missing value  #false >> value exists

#2️⃣ notnull() : chicks which values are  present
print(df.notnull())

#3️⃣ dropna() :drops the entire row containing missing values
print(df.dropna())

#4️⃣ fillna() : it will replace the missing values with the given values
print(df.fillna("banglore")) # it will replace the nan value by the banglore

#5️⃣ replace() : it will replace the original data by the another new data
print(df.replace("delhi","manglore"))

# Strategies for Handling Missing Data
#1️⃣ Replace with Mean : mean = average of the all values of column
new_value=df["age"].fillna(df["age"].mean(),inplace=True)
print(new_value)

#2️⃣ Replace with Median :median = middle value
new_value=df["age"].fillna(df["age"].median(),inplace=True)
print(new_value)

#3️⃣ Replace with Mode : mode=most frequent value
new_value=df["age"].fillna(df["age"].mode()[0],inplace=True)
print(new_value)

#3️⃣ Replace with Mode : copies the privious the value to the Nan value
print(df.fillna("ffill"))

#5️⃣ Backward Fill : copies the next value to the Nan value
print(df.fillna("bfill"))


#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>7️⃣ Data Cleaning
# data cleaning means fixing the incorrect or messy data
# remove duplicates
# fix column names
# change data types
# remove extra spaces


import pandas as pd
data={
    "name":["ranjitha","naveen","ranjitha","kantaraju"],
    "age":[13.01,24,45,51],
    "city":["banglore","mysore","banglore","manglore"]
}
df=pd.DataFrame(data)
print(df)

# 1️⃣ Remove Duplicates :
print(df.drop_duplicates("name"))

# 2️⃣ Rename Columns :
df.rename(columns={"name":"new_name"},inplace=True)
print(df)

# 3️⃣ Change Data Types 
df["age"] = df["age"].astype("int")
print(df["age"])

#4️⃣ Strip Spaces :sometimes columns have spaces
df["new_name"]=df["new_name"].str.strip()
print(df["new_name"])

#5️⃣ Replace Values
df["city"]=df["city"].replace("banglore","bglore",inplace=True)
print(df["city"])

#>>>>>>>>>>>>>>>>>>>>>>>8️⃣ Sorting Data
#Sorting organizes data in ascending or descending order.

#1️⃣ sort_values() : sort the data based on column values
sorted_age=df.sort_values("age")#ascending
print(sorted_age)
#Descending Order  
sorted_age=df.sort_values("age",ascending=False)
print(sorted_age)

#2️⃣ sort_index() : sort based on the index
print(df.sort_index())

#Sorting by Multiple Columns
import pandas as pd
data={
    "name":["ranjitha","naveen","ranjitha","kantaraju"],
    "age":[13.01,24,5,51],
    "city":["banglore","mysore","banglore","manglore"]
}
df=pd.DataFrame(data)
print(df)
print(df.sort_values(["age","city"]))































































































































































































