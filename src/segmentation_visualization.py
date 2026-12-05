import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "customer_segments.csv"
OUTPUT_DIR = BASE_DIR / "outputs" / "segmentation_charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load data
df = pd.read_csv(DATA_PATH)

sns.set_theme(style="whitegrid")

# 1. Customer distribution by segment
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="Segment",
    order=df["Segment"].value_counts().index
)

plt.title("Customer Distribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "customer_distribution.png", dpi=300)
plt.close()

# 2. Revenue contribution by segment
revenue = df.groupby("Segment")["Monetary"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
revenue.plot(kind="bar")

plt.title("Revenue Contribution by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_contribution.png", dpi=300)
plt.close()

# 3. Average customer spending
average_spending = df.groupby("Segment")["Monetary"].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
average_spending.plot(kind="bar")

plt.title("Average Customer Spending by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Average Spending")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "average_spending.png", dpi=300)
plt.close()

# 4. Recency vs Monetary
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Recency",
    y="Monetary",
    hue="Segment",
    alpha=0.7
)

plt.title("Customer Recency vs Monetary Value")
plt.xlabel("Recency (Days)")
plt.ylabel("Total Customer Spending")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "recency_vs_monetary.png", dpi=300)
plt.close()

# 5. Frequency distribution
plt.figure(figsize=(10, 6))

sns.countplot(
    data=df,
    x="Frequency",
    hue="Segment"
)

plt.title("Purchase Frequency by Customer Segment")
plt.xlabel("Number of Distinct Orders")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "frequency_distribution.png", dpi=300)
plt.close()

print("\n" + "=" * 55)
print("CUSTOMER SEGMENTATION VISUALIZATIONS COMPLETED!")
print("=" * 55)

print("\nGenerated Charts:")
for file in OUTPUT_DIR.glob("*.png"):
    print(file.name)

print("\nOutput Folder:", OUTPUT_DIR)