import pandas as pd
data={
    "Name":["kunal","Rahul","Aman"],
    "Age":[20,21,22],
    "City":["Lucknow","Delhi","Mumbai"]
}
df=pd.DataFrame(data)
print(df)
df.to_excel("excel.xlsx",index=False)
df.to_csv("data.csv",index=False)
df.to_json("data.json",index=False)