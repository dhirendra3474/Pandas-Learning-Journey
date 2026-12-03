
import pandas as pd

# Creating first DataFrame
df1 = pd.DataFrame({
    "Name": ["Aman", "Rahul", "Kunal"],
    "Age": [20, 21, 22],
    "City": ["Ayodhya", "Lucknow", "Delhi"]
})

# Creating second DataFrame
df2 = pd.DataFrame({
    "Name": ["Rohit", "Vikas", "Ankit"],
    "Age": [23, 24, 25],
    "City": ["Kanpur", "Varanasi", "Jaipur"]
})

# Display first DataFrame
print("First DataFrame:")
print(df1)

# Display second DataFrame
print("\nSecond DataFrame:")
print(df2)

# Concatenate rows (vertical)
result1 = pd.concat([df1, df2])

print("\nAfter Row Concatenation:")
print(result1)

# Reset index
result2 = pd.concat([df1, df2], ignore_index=True)

print("\nAfter Resetting Index:")
print(result2)

# Concatenate columns (horizontal)
result3 = pd.concat([df1, df2], axis=1)

print("\nAfter Column Concatenation:")
print(result3)

# Concatenate using keys
result4 = pd.concat(
    [df1, df2],
    keys=["First", "Second"]
)

print("\nAfter Concatenation Using Keys:")
print(result4)

# Display final shape
print("\nShape of Result:", result2.shape)
