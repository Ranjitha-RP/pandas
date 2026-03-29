#>>>>>>>>>1️⃣6️⃣ Encoding Categorical Variables
#Machine Learning models cannot understand text (categorical data) like:
# Male, Female, Bangalore, Mysore
# 👉 So we convert them into numerical format (numbers) 

# 1️⃣ One-Hot Encoding (get_dummies())
# ✅ Meaning

# Each category becomes a separate column with values:

# 1 → present
# 0 → not present
import pandas as pd

df=pd.DataFrame({
    "gender":["male","female","male","female"]
})
encoded=pd.get_dummies(df["gender"])
print(encoded)

# 2️⃣ Label Encoding
# ✅ Meaning

# Each category is assigned a unique number
import pandas as pd

df=pd.DataFrame({
    "gender":["male","female","male","female"]
})
df["gender"]=df["gender"].map({
    "male":0,
    "female":1
})
print(df)

#>>>>>>>>>>>>>>>>>>>>>>>>>1️⃣7️⃣ Correlation Analysis
#Correlation measures the relationship between two numerical columns.

# +1 → Strong positive relation
# 0  → No relation
# -1 → Strong negative relation

#1️⃣ corr()
#it measures the correlation between all numerical columns
import pandas as pd

df=pd.DataFrame({
    "age":[20,30,40,50],
    "marks":[100,200,300,400],
    "hours":[2,3,4,5]
})
print(df)
print(df.corr()) # it shows +ve1 realtion ship buz they are strongly connected

 #correlation matrix : the output is itself a correlation matrix

# >>>>>>>>>>>>>>>>>>>>>>>>>>1️⃣8️⃣ Working with Dates
# handling date and time in pandas

#1️⃣ to_datetime()
import pandas as pd
df=pd.DataFrame({
    "date":["2024-01-23","2034-07-23","2024-01-01","2024-02-15","2024-03-20"]
})
print(df)
print(type("date"))
df["date"]=pd.to_datetime(df["date"]) #Converts string → datetime format.

print(type(df["date"])) 


#2️⃣ Extract Year / Month / Day
import pandas as pd
df=pd.DataFrame({
    "date":["2024-01-23","2034-07-23","2024-01-01","2024-02-15","2024-03-20"]
})
df["date"] = pd.to_datetime(df["date"])



# df["date"]=df["date"].dt.date
df["year"]=df["date"].dt.year
df["day"]=df["date"].dt.day

print(df)

#3️⃣ Time Indexing: using date as a index

import pandas as pd
df=pd.DataFrame({
    "date":["2024-01-23","2034-07-23","2024-01-01","2024-02-15","2024-03-20"]
})
df.set_index("date",inplace=True)
print(df)


#1️⃣9️⃣ Sampling Data : Selecting random subset of data.

# df.sample(n)
# df.sample(frac=)
#1️⃣ Random Rows
import pandas as pd

df = pd.DataFrame({
    "A":[1,2,3,4,5],
    "B":[10,20,30,40,50]
})

print(df.sample(2)) # 2 means any two random rows

# 2️⃣ Fraction Sampling 

import pandas as pd

df = pd.DataFrame({
    "A":[1,2,3,4,5],
    "B":[10,20,30,40,50]
})
print(df.sample(frac=0.5))


#2️⃣0️⃣ Exporting Cleaned Data : saving processed dataframe into files

#1️⃣ to_csv()

import pandas as pd

df = pd.DataFrame({
    "A":[1,2,3,4,5],
    "B":[10,20,30,40,50]
})
print(df)
df.to_csv("output.csv",index=False)
print(df)

#2️⃣ to_excel()

df.to_excel("excel.xlsx",index=False)
print(df)

#3️⃣ to_json() 

df.to_json("output.json")
print(df)


