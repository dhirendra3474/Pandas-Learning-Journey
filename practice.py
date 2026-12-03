# # Q21. Ek DataFrame me Name, Age, City columns hain. Sirf Name column select karne ka code likho.
# import pandas as pd
# data1={
#     "Name":["kunal","sumit","sujeet","kamal","saurabh"],
#     "Age":[20,30,40,50,60],
#     "City":["delhi","gurgaon","America","noida","ayodhya"]
# }
# df1=pd.DataFrame(data1)
# print(df1["Name"])

# # Q22. Age column me se sirf woh rows select karo jinki Age > 20 hai.
# print(df1[df1["Age"]>20])

# # Q23. Age > 20 AND City == "Delhi" wali rows select karo.

# # Q24. City == "Delhi" wali rows ko exclude karke baaki rows select karo. (~ use karo.)
# # print(~[df1[df1["City"]=="delhi"]])

# # Q25. DataFrame ki shape check karne ka code likho.
# print(df1.shape)

# # Q26. DataFrame ke column names check karne ka code likho.
# print(df1.columns)

# # Q27. DataFrame ki first 3 rows display karo.
# print(df1.head(4))

# # Q28. DataFrame ki last 2 rows display karo.
# print(df1.tail(3))

# # Q29. DataFrame ki information — data types, non-null values etc. — dekhne ka code likho.
# print(df1.info())

# # Q30. Numerical columns ki statistical summary dekhne ka code likho.
# print(df1.describe())

# import pandas as pd
# data={
#     "Name":["Kunal","Sumit","Shubham","sujeet","Sudama","Aman","Abhijeet","dinesh","Durgesh"],
#     "Age":[20,30,40,50,60,24,60,40,10],
#     "Performance_score":[2.2,6.3,9.3,5,6,5.0,6.4,6.2,7.5],
#     "Grade":["A+","A+","o","F","A","A","A","A","A+"]
# }
# df=pd.DataFrame(data)
# print(df)
# print(df.describe())
# print(df.info())
# salary=df[(df["Age"]>20) & (df["Performance_score"]>2)]
# print(salary)
import pandas as pd

data1={
    "Name":["kunal","sumit","sujeet","kamal","saurabh"],
    "Age":[20,None,40,50,60],
    "City":["delhi","gurgaon","America","noida","ayodhya"]
}
df=pd.DataFrame(data1)
print(df)

print(df.isnull())
df["Age"]=df["Age"].interpolate()
print(df)