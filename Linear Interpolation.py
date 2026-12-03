import pandas as pd
data={
    "Name":["kunal","Akshat","Sumit","Rajan","sujeet","Pranav","Rajeev"],
    "Age":[20,None,40,50,60,65,40],
    "Salary":[10000,None,20000,10000,30000,500000,30000]
}

df=pd.DataFrame(data)
df["Age"]=df["Age"].interpolate(method="linear")
df["Salary"]=df["Salary"].interpolate(method="linear")
print(df)