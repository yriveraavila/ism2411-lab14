
import pandas as pd

# Exercise 1: Inspect the messy sales data
df = pd.read_csv("data/messy_sales.csv")

print("DataFrame Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# Exercise 2: Standardize column names

df.columns = df.columns.str.lower().str.replace(" ", "_")

print("\nStandardized Column Names:")
print(df.columns.tolist())

# Exercise 3: Handle missing values
print("\nShape Before Cleaning:", df.shape)

df = df.dropna(subset=["order_id", "order_date"])

numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].mean())

print("Shape After Cleaning:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())