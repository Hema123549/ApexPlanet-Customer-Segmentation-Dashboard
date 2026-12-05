import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "ApexPlanet_DataAnalytics_Dataset.xlsx"
SEGMENT_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

# Load datasets
raw_df = pd.read_excel(RAW_PATH)
segment_df = pd.read_csv(SEGMENT_PATH)

# Calculate KPIs
total_revenue = raw_df["Total_Sales"].sum()

total_customers = raw_df["Customer_ID"].nunique()

average_customer_value = total_revenue / total_customers

customer_frequency = raw_df.groupby("Customer_ID")["Order_ID"].nunique()

repeat_customers = (customer_frequency > 1).sum()

repeat_customer_rate = (repeat_customers / total_customers) * 100

high_value_segments = [
    "High-Value Occasional",
    "Loyal High-Value"
]

high_value_revenue = segment_df[
    segment_df["Segment"].isin(high_value_segments)
]["Monetary"].sum()

high_value_revenue_share = (
    high_value_revenue / total_revenue
) * 100

# KPI report
kpi_report = pd.DataFrame({
    "KPI": [
        "Total Revenue",
        "Total Customers",
        "Average Customer Value",
        "Repeat Customer Rate",
        "High-Value Customer Revenue Share"
    ],
    "Value": [
        round(total_revenue, 2),
        total_customers,
        round(average_customer_value, 2),
        round(repeat_customer_rate, 2),
        round(high_value_revenue_share, 2)
    ]
})

# Save report
kpi_report.to_csv(OUTPUT_DIR / "business_kpi_report.csv", index=False)

# Display results
print("\n" + "=" * 55)
print("BUSINESS KPI REPORT")
print("=" * 55)

for _, row in kpi_report.iterrows():
    print(f"{row['KPI']}: {row['Value']}")

print("\nKPI Report Saved Successfully!")
print("=" * 55)