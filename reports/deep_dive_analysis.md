# Customer Segmentation & Revenue Intelligence System

## 1. Project Overview

This project focuses on analysing customer purchasing behaviour and revenue contribution using customer segmentation techniques. The objective is to identify valuable customer groups and support data-driven business decisions.

## 2. Business Objectives

- Analyse customer purchasing behaviour.
- Identify different customer value segments.
- Understand revenue contribution across segments.
- Measure repeat customer behaviour.
- Provide actionable business recommendations.

## 3. Dataset Overview

- Total Transactions: 1,000
- Unique Customers: 947
- Total Revenue: ₹139,399,439.65
- Unique Order IDs: 992
- Dataset Period: January 2025 – January 2026

## 4. Methodology

### Data Investigation
Examined dataset structure, missing values, duplicates, customer information and purchasing patterns.

### RFM Analysis
Created customer-level metrics:

- Recency: Days since the customer's last purchase.
- Frequency: Number of distinct orders.
- Monetary: Total spending by each customer.

### Customer Segmentation

Applied K-Means clustering using standardized Recency, Frequency and Monetary values.

Four customer segments were selected for business interpretability.

## 5. Customer Segmentation Results

| Segment | Customers | Average Frequency | Average Monetary Value |
|---|---:|---:|---:|
| Dormant Low-Value | 360 | 1.00 | ₹92,270.82 |
| Recent Low-Value | 356 | 1.00 | ₹92,575.84 |
| High-Value Occasional | 179 | 1.00 | ₹318,721.47 |
| Loyal High-Value | 52 | 2.02 | ₹311,034.65 |

## 5.1 Model Evaluation

The K-Means algorithm was evaluated using Silhouette Scores for different cluster counts.

| Number of Clusters | Silhouette Score |
|---|---:|
| 2 | 0.6597 |
| 3 | 0.4023 |
| 4 | 0.4368 |
| 5 | 0.4228 |
| 6 | 0.3914 |

Although K=2 achieved the highest silhouette score, K=4 was selected to provide more meaningful business-level customer segments.

This selection prioritizes business interpretability while acknowledging the trade-off in clustering quality.

## 6. Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Revenue | ₹139.40 Million |
| Total Customers | 947 |
| Average Customer Value | ₹147,201.10 |
| Repeat Customer Rate | 5.49% |
| High-Value Customer Revenue Share | 52.53% |

## 6.1 Data Visualizations

### Customer Distribution
![Customer Distribution](../outputs/segmentation_charts/customer_distribution.png)

### Revenue Contribution
![Revenue Contribution](../outputs/segmentation_charts/revenue_contribution.png)

### Average Customer Spending
![Average Spending](../outputs/segmentation_charts/average_spending.png)

### Customer Frequency
![Customer Frequency](../outputs/segmentation_charts/frequency_distribution.png)

### Recency vs Monetary Analysis
![Recency vs Monetary](../outputs/segmentation_charts/recency_vs_monetary.png)

## 7. Key Business Insights

1. High-Value Occasional customers represent a major revenue-generating group.
2. Loyal High-Value customers demonstrate stronger repeat purchasing behaviour.
3. Dormant Low-Value customers may benefit from re-engagement campaigns.
4. High-value segments contribute 52.53% of total revenue.
5. The repeat customer rate indicates an opportunity to improve customer retention.

## 8. Business Recommendations

- Introduce loyalty rewards for repeat customers.
- Develop personalized offers for high-value customers.
- Use targeted campaigns to re-engage dormant customers.
- Encourage recent low-value customers to make additional purchases.
- Monitor customer segment performance regularly.

## 9. Tools and Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Power BI
- Microsoft Excel

## 10. Conclusion

The project demonstrates how customer-level RFM analysis and K-Means clustering can help businesses understand customer value and purchasing behaviour.

The interactive Power BI dashboard provides insights into customer distribution, revenue contribution, spending, recency and purchase frequency, supporting informed business decisions.

## Interactive Power BI Dashboard

The interactive dashboard provides a consolidated view of customer segments, revenue contribution, customer spending patterns, recency and purchase frequency. Users can explore the results using Category, Gender, City and Customer Segment filters.

![Customer Segmentation Dashboard](../outputs/dashboard_preview.png)