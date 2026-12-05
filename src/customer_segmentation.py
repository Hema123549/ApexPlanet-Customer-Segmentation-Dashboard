import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "raw" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_excel(DATA_PATH)

# Convert order date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Reference date for recency calculation
reference_date = df["Order_Date"].max()

# Customer-level aggregation
customer_data = df.groupby("Customer_ID").agg(
    Last_Purchase_Date=("Order_Date", "max"),
    Frequency=("Order_ID", "nunique"),
    Monetary=("Total_Sales", "sum"),
    Total_Quantity=("Quantity", "sum"),
    Average_Age=("Age", "median"),
    Gender=("Gender", lambda x: x.mode().iloc[0]),
    City=("City", lambda x: x.mode().iloc[0] if not x.mode().empty else "Unknown")
).reset_index()

# Calculate Recency
customer_data["Recency"] = (
    reference_date - customer_data["Last_Purchase_Date"]
).dt.days

# Reorder columns
customer_data = customer_data[
    [
        "Customer_ID",
        "Last_Purchase_Date",
        "Recency",
        "Frequency",
        "Monetary",
        "Total_Quantity",
        "Average_Age",
        "Gender",
        "City"
    ]
]

# Save customer-level dataset
output_path = OUTPUT_DIR / "customer_rfm_dataset.csv"
customer_data.to_csv(output_path, index=False)

# Display results
print("\n" + "=" * 60)
print("CUSTOMER-LEVEL RFM ANALYSIS")
print("=" * 60)

print("\nCustomer Dataset Shape:", customer_data.shape)

print("\nRFM Summary:")
print(customer_data[["Recency", "Frequency", "Monetary"]].describe())

print("\nFrequency Distribution:")
print(customer_data["Frequency"].value_counts().sort_index())

print("\nTop 10 Customers by Revenue:")
print(
    customer_data.nlargest(10, "Monetary")[
        ["Customer_ID", "Frequency", "Monetary", "Recency"]
    ]
)

print("\nTotal Customers:", customer_data["Customer_ID"].nunique())

print("\nSaved File:", output_path)

print("\n" + "=" * 60)
print("CUSTOMER RFM DATASET CREATED SUCCESSFULLY!")
print("=" * 60)