import pandas as pd
data={
    "Name":["Kunal","Sumit","Sujeet","Aman","Shubham","Ramesh","Sanjay","Vijay","Suresh","Rajeev"],
    "Age":[20,30,40,50,60,20,45,56,52,25],
}
df=pd.DataFrame(data)
print(df)

df["Grade"]=[1,2,3,4,6,7,5,6,8,5]
print(df)
df["Salary"]=[20000,10000,40000,50000,60000,20000,50000,6000,4000,5000,]
df["Bonuses"]=df["Salary"]*0.10
df["Updated_salary"]=df["Salary"]+df["Bonuses"]
print(df)

df.insert(2,"City",["Ayodhya","Noida","Gurgram","Delhi","Punjab","New Delhi","Haryana","Lucknow","Mumbai","Panipat"])
print(df)

<<<<<<< HEAD
=======
df.loc[9,"City"]="Gurugram"
print(df)

df["Age"]=df["Age"]+2
print(df)

df=df.drop("Grade",axis=1)
print(df)

df=df.drop(["Bonuses","Updated_salary"],axis=1)
print(df)




>>>>>>> c4ccd76c9f07c673ee3991832687512bc0147949

