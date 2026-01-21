import pandas as pd

# Load data
df = pd.read_csv('customer_transactions_final.csv')

# Basic info
print("Dataset Shape:", df.shape)
print("\nColumn Names:")
for col in df.columns:
    print(f"  - {col}")

print("\n" + "="*80)
print("Data Types:")
print(df.dtypes)

print("\n" + "="*80)
print("First 3 Rows:")
print(df.head(3))

print("\n" + "="*80)
print("Numeric Columns Summary:")
print(df.describe())

print("\n" + "="*80)
print("Missing Values:")
print(df.isnull().sum())

print("\n" + "="*80)
print("Categorical Columns Unique Counts:")
cat_cols = df.select_dtypes(include='object').columns
for col in cat_cols:
    print(f"  - {col}: {df[col].nunique()} unique values")
