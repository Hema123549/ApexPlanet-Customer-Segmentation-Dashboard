import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "customer_rfm_dataset.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

# Load customer RFM dataset
df = pd.read_csv(INPUT_PATH)

# Select RFM features
features = ["Recency", "Frequency", "Monetary"]

X = df[features]

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Evaluate different cluster counts
print("\n" + "=" * 60)
print("K-MEANS CUSTOMER SEGMENTATION")
print("=" * 60)

print("\nCLUSTER EVALUATION")
print("-" * 40)

for k in range(2, 7):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)

    print(f"Clusters: {k} | Silhouette Score: {score:.4f}")

# Final model
optimal_k = 4

kmeans = KMeans(
    n_clusters=optimal_k,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

# Generate cluster summary
cluster_summary = df.groupby("Cluster").agg(
    Customer_Count=("Customer_ID", "count"),
    Average_Recency=("Recency", "mean"),
    Average_Frequency=("Frequency", "mean"),
    Average_Monetary=("Monetary", "mean"),
    Total_Revenue=("Monetary", "sum")
).reset_index()

# Assign business-friendly segment names
segment_mapping = {
    0: "Dormant Low-Value",
    1: "Recent Low-Value",
    2: "High-Value Occasional",
    3: "Loyal High-Value"
}

df["Segment"] = df["Cluster"].map(segment_mapping)
cluster_summary["Segment"] = cluster_summary["Cluster"].map(segment_mapping)

# Save results
df.to_csv(
    OUTPUT_DIR / "customer_segments.csv",
    index=False
)

cluster_summary.to_csv(
    OUTPUT_DIR / "cluster_summary.csv",
    index=False
)

print("\nCLUSTER SUMMARY")
print("-" * 40)
print(cluster_summary)

print("\nTotal Customers:", len(df))
print("Number of Clusters:", optimal_k)

print("\nCustomer Segmentation Completed Successfully!")
print("=" * 60)