import pandas as pd
data={
    "Name":["Kunal","Sumit","Sujeet","Subham","Naseeb","Shivansh","Aman"],
    "Age":[20,30,40,50,60,80,70],
    "Salary":[20000,30000,58000,60000,70000,800.00,90000]
}
df=pd.DataFrame(data)
print(df)
print(df.describe())
print(df.info())

cr=pd.read_csv("step-counter-survey.csv")
print(cr)
print(cr.info())
print(cr.describe())