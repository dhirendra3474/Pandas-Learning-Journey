import pandas as pd
data1 = {
    'Car_ID': [101, 102, 103, 104, 105, 106, 107, 108],
    'Brand': ['Toyota', 'Honda', 'Ford', 'BMW', 'Toyota', 'Audi', 'Honda', 'Ford'],
    'Model': ['Corolla', 'Civic', 'Mustang', 'X5', 'Camry', 'A4', 'Accord', 'Focus'],
}

df1 = pd.DataFrame(data1)

data2={
    'Car_ID': [101, 102, 103, 104, 111, 106, 107, 108],
    'Price': [20000, 22000, 25000, 35000, 24000, 30000, 23000, 21000],
}
df2 = pd.DataFrame(data2)
# Merging the two DataFrames on 'Car_ID' column using inner join
print("Inner Join Result:")
result_inner=pd.merge(df1,df2,on='Car_ID',how='inner')
print(result_inner)

# Merging the two DataFrames on 'Car_ID' column using outer join
print("Outer Join Result:")
result_outer=pd.merge(df1,df2,on='Car_ID',how='outer')
print(result_outer)

# Merging the two DataFrames on 'Car_ID' column using left join
print("Left Join Result:")
result_left=pd.merge(df1,df2,on='Car_ID',how='left')
print(result_left)
# Merging the two DataFrames on 'Car_ID' column using right join
