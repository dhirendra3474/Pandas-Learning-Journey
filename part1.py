import pandas as pd
df=pd.read_csv("step-counter-survey.csv",encoding="latin-1")
print(df)
print(df.isnull())

df=pd.read_excel("population.xlsx")
print(df)