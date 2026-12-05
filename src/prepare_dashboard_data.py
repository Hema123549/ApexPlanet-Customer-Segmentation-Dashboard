import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
SEGMENT_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"

OUTPUT_DIR = BASE_DIR / "dashboard" / "data"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
transactions = pd.read_excel(RAW_PATH)
customers = pd.read_csv(SEGMENT_PATH)

# Convert dates
transactions["Order_Date"] = pd.to_datetime(
    transactions["Order_Date"]
)

# Save transaction-level data
transactions.to_csv(
    OUTPUT_DIR / "transactions.csv",
    index=False
)

# Save customer segmentation data
customers.to_csv(
    OUTPUT_DIR / "customer_segments.csv",
    index=False
)

# Create segment-level summary
segment_summary = customers.groupby("Segment").agg(
    Customer_Count=("Customer_ID", "count"),
    Total_Revenue=("Monetary", "sum"),
    Average_Spending=("Monetary", "mean"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean")
).reset_index()

segment_summary.to_csv(
    OUTPUT_DIR / "segment_summary.csv",
    index=False
)

# Save KPI report
kpis = pd.read_csv(
    BASE_DIR / "outputs" / "business_kpi_report.csv"
)

kpis.to_csv(
    OUTPUT_DIR / "business_kpis.csv",
    index=False
)

print("\n" + "=" * 55)
print("POWER BI DATA PREPARATION COMPLETED!")
print("=" * 55)

print("\nGenerated Files:")
for file in OUTPUT_DIR.glob("*.csv"):
    print(file.name)

print("\nSegment Summary:")
print(segment_summary)

print("\nDashboard data ready for Power BI!")
print("=" * 55)