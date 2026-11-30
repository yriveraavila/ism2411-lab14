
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

# Exercise 4: Fix data types

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("\nDates converted to NaT:", df["order_date"].isna().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\nUpdated Data Types:")
print(df.dtypes)

# Exercise 5: Check duplicates

print("\nDuplicate Rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape After Removing Duplicates:", df.shape)
