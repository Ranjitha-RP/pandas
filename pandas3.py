#>>>>>>>>>>>>>>>>>>>9️⃣ Aggregation
import pandas as pd

data = {
    "name": ["A", "B", "C", "D"],
    "salary": [10000, 20000, 15000, 30000],
    "age": [23, 25, 22, 30]
}

df = pd.DataFrame(data)
print(df)

#📌 1. sum() : adds all the values of column
print(df["salary"].sum())

#📌 2. mean() : average value
print(df["salary"].mean())

#📌 3. median() : middle value after sorting
print(df["salary"].median())

#📌 4. min() : smallest value in the column
print(df["salary"].min())

#📌 5. max() : largest value in the column
print(df["salary"].max())

#📌 6. count() : counts non-null values
print(df["salary"].count())

#📌 7. std() :standard deviation (spread of data)
print(df["salary"].std().round(2))

#>>>>>>>>>>>>>>>>>>>>>>🔟 GroupBy
#groupby() is used to split data into groups and apply aggregation
# Department-wise salary analysis
# City-wise population
# Product-wise sales
# Category-based insights

import pandas as pd
data = {
    "name": ["A", "B", "C", "D", "E"],
    "department": ["IT", "HR", "IT", "HR", "IT"],
    "salary": [10000, 20000, 15000, 30000, 25000]
}

df = pd.DataFrame(data)
print(df)

#📌 1. groupby() : groups the data based on the column
print(df.groupby("department"))
#👉 Output is an object (not readable directly)

#📌 2. groupby + mean() :
print(df.groupby("department")["salary"].mean())

#📌 3. groupby + sum() : 
print(df.groupby("department")["salary"].sum())

#📌 4. groupby + count() :
print(df.groupby("department")["salary"].count())

#📌 5. Multiple Columns Grouping : Group using more than one column
data = {
    "name": ["A", "B", "C", "D"],
    "department": ["IT", "IT", "HR", "HR"],
    "city": ["BLR", "MYS", "BLR", "MYS"],
    "salary": [10000, 20000, 15000, 30000]
}

df = pd.DataFrame(data)
print(df.groupby(["department","name"])["salary"].sum())
print(df.groupby(["department","city"])["salary"].sum())

#📌 6. Multiple Aggregations :
print(df.groupby("department")["salary"].agg(["sum","mean","max"]))

#🔥 GroupBy + Multiple Columns + Multiple Aggregations (Advanced)

import pandas as pd

data = {
    "name": ["A","B","C","D","E","F"],
    "department": ["IT","IT","HR","HR","IT","HR"],
    "city": ["BLR","MYS","BLR","MYS","BLR","MYS"],
    "salary": [10000,20000,15000,30000,25000,35000],
    "age": [23,25,22,30,28,35]
}

df = pd.DataFrame(data)
print(df)
#🧩 1. GroupBy with Multiple Columns : GROUP using more than one column
df1=df.groupby(["department","city"])
print(df1)

#🧩 2. Multiple Aggregations on Single Column 
print(df.groupby(["department","city"])["salary"].agg(["sum","mean","max"]))

#🧩 3. Multiple Columns + Multiple Aggregations :
print(
    df.groupby(["department","city"]).agg({
        "salary":["sum","mean","max"],
        "age":["min","max"]
    })
)

print(
    df.groupby(["department","city"]).agg({
        "salary":["mean","median","std"],
        "age":["min","max","mean"]
    })
)

#🧩 4. Rename Aggregation Columns (Clean Output) 
print(
    df.groupby(["department","city"]).agg(
        total_salary=("salary","sum"),
        avg_salary=("salary","mean"),
        max_age=("age","max")
    )
)

#🧩 5. Reset Index (Important) :
result=df.groupby(["department","city"]).agg(
    total_salary=("salary","sum"),
    avg_salary=("salary","mean")
).reset_index()
print(result)







































































































