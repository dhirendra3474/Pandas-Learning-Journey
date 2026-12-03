import pandas as pd
data={
    "Name":["Sumit","Subham","Sujeet","Aman"],
    "Age":[10,20,30,50],
    "Salary":[10000,2000,30000,40000]
}
print("---This is my DataFrame---")
df=pd.DataFrame(data)
print(df)

print(df.shape)
print(df.columns)
print(df.columns.tolist())
print(df.tail(2))
print(df.head(2))
