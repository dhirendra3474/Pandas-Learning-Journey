import pandas as pd
phone_data = {
    'Phone_ID': range(1, 21),
    'Brand': ['Motorola', 'Motorola', 'Xiaomi', 'Xiaomi', 'Apple', 'Motorola', 'Google', 'Samsung', 'Google', 'OnePlus', 'Apple', 'Samsung', 'Apple', 'OnePlus', 'Xiaomi', 'Google', 'Samsung', 'Motorola', 'Apple', 'Samsung'],
    'Model': ['Edge 40', 'Razr 40', 'Poco F5', 'Xiaomi 14', 'iPhone 15', 'G84', 'Pixel 7a', 'Galaxy S24', 'Pixel 8', 'OnePlus Nord 3', 'iPhone 15 Pro', 'Galaxy A54', 'iPhone 14', 'OnePlus 12', 'Redmi Note 13', 'Pixel 8 Pro', 'Galaxy Z Flip 5', 'Razr 40', 'iPhone SE', 'Galaxy S23'],
    'Operating_System': ['Android', 'Android', 'Android', 'Android', 'iOS', 'Android', 'Android', 'Android', 'Android', 'Android', 'iOS', 'Android', 'iOS', 'Android', 'Android', 'Android', 'Android', 'Android', 'iOS', 'Android'],
    'Release_Year': [2022, 2022, 2022, 2022, 2025, 2022, 2023, 2025, 2024, 2023, 2024, 2023, 2023, 2024, 2024, 2023, 2024, 2023, 2022, 2023],
    'RAM_GB': [8, 16, 16, 6, 4, 12, 4, 8, 4, 8, 8, 6, 6, 16, 8, 12, 8, 8, 4, 8],
    'Storage_GB': [128, 512, 128, 512, 256, 64, 64, 512, 128, 64, 256, 128, 128, 512, 256, 128, 256, 256, 64, 128],
    'Battery_mAh': [4457, 4065, 5466, 4696, 4735, 5130, 5354, 5301, 5093, 4469, 3274, 4920, 3945, 5100, 5000, 4850, 3700, 4200, 2018, 3900],
    'Price_INR': [32784, 22016, 72778, 46436, 72201, 47974, 60760, 120463, 110080, 22208, 105658, 43167, 76816, 67202, 28746, 96044, 96044, 57588, 41244, 76816],
    'Rating': [4.5, 3.6, 4.1, 3.7, 4.3, 4.7, 4.6, 4.0, 3.8, 4.6, 4.8, 4.2, 4.4, 4.7, 4.0, 4.5, 4.1, 3.9, 3.8, 4.3],
    'Status': ['Discontinued', 'In Stock', 'Out of Stock', 'Out of Stock', 'In Stock', 'Discontinued', 'In Stock', 'Out of Stock', 'Out of Stock', 'Out of Stock', 'In Stock', 'In Stock', 'In Stock', 'In Stock', 'In Stock', 'Out of Stock', 'In Stock', 'In Stock', 'Discontinued', 'In Stock']
}

df=pd.DataFrame(phone_data)
df.set_index('Phone_ID',inplace=True)
print(df)

# Grouping in Single column
Grouped_column=df.groupby("Brand")["Model"].apply(list)
print(Grouped_column)

Grouped_column1=df.groupby("Release_Year")["RAM_GB"].apply(list)
print(Grouped_column1)

# Grouping in multiple columns
Grouped_column3=df.groupby(['Operating_System','Release_Year'])[['RAM_GB','Storage_GB']].agg(list)
print(Grouped_column3)

Grouped_column4=df.groupby(['Brand','Model','Battery_mAh','Status'])[['Price_INR']].agg(list)
print(Grouped_column4)

# Saving file into Excel Sheet
Grouped_column3.to_excel("Grouped_column3.xlsx",sheet_name="Grouped_column3")
print("Grouped_column3.xlsx file is created successfully")
print(Grouped_column3)

# Reading the saved Excel file
df_grouped = pd.read_excel("Grouped_column3.xlsx", sheet_name="Grouped_column3")
print("Grouped_column3.xlsx file is read successfully")
print(df_grouped)

print(df_grouped.isnull().sum())
print(df_grouped['Operating_System'].fillna('normal value', inplace=True))

