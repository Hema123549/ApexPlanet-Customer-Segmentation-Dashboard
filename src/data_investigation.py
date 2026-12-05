import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "raw" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_excel(DATA_PATH)

print("\n" + "=" * 60)
print("CUSTOMER SEGMENTATION - DATA INVESTIGATION")
print("=" * 60)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("-" * 40)
print("Dataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())

# 2. Data types
print("\n2. DATA TYPES")
print("-" * 40)
print(df.dtypes)

# 3. Missing values
print("\n3. MISSING VALUES")
print("-" * 40)

missing_report = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100
})

print(missing_report)

missing_report.to_csv(
    OUTPUT_DIR / "missing_values_report.csv"
)

# 4. Duplicate records
print("\n4. DUPLICATE RECORDS")
print("-" * 40)
print("Exact Duplicate Rows:", df.duplicated().sum())

# 5. Unique customer and order information
print("\n5. CUSTOMER AND ORDER ANALYSIS")
print("-" * 40)

print("Total Transaction Records:", len(df))
print("Unique Customers:", df["Customer_ID"].nunique())
print("Unique Order IDs:", df["Order_ID"].nunique())

customer_orders = df.groupby("Customer_ID")["Order_ID"].nunique()

print("Customers with One Order:", (customer_orders == 1).sum())
print("Customers with Multiple Orders:", (customer_orders > 1).sum())

# 6. Customer name consistency
print("\n6. CUSTOMER NAME CONSISTENCY")
print("-" * 40)

name_counts = df.groupby("Customer_ID")["Customer_Name"].nunique()
inconsistent_customers = (name_counts > 1).sum()

print("Customers with Inconsistent Names:", inconsistent_customers)

# 7. Numerical summary
print("\n7. NUMERICAL SUMMARY")
print("-" * 40)
print(df.describe())

df.describe().to_csv(
    OUTPUT_DIR / "numerical_summary.csv"
)

# 8. Categorical summary
print("\n8. CATEGORICAL SUMMARY")
print("-" * 40)

for column in df.select_dtypes(include="object").columns:
    print(f"\n{column}:")
    print(df[column].value_counts().head(10))

# 9. Date range
print("\n9. ORDER DATE ANALYSIS")
print("-" * 40)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], errors="coerce"
)

print("Earliest Order Date:", df["Order_Date"].min())
print("Latest Order Date:", df["Order_Date"].max())

print("\n" + "=" * 60)
print("DATA INVESTIGATION COMPLETED SUCCESSFULLY!")
print("=" * 60)