import pandas as pd
data=pd.DataFrame({
    "Name":["Sumit","Subham","Sujeet","Aman"],
    "Age":[10,20,30,50],
    "Salary":[10000,2000,30000,40000]
})
data_2=pd.DataFrame({
    "Name":["Suneel","Akshay","Salik","Aman"],
    "Employee_ID":[1,2,3,4],
    "Bonus":[0.10,0.20,0.30,0.4]
})

merged_data=pd.merge(data,data_2,on="Name",how="left")
print(merged_data)