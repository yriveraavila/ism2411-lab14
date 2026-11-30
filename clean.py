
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