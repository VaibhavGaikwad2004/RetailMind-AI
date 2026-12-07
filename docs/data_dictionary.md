
# RetailMind AI — Data Dictionary

## 1. Overview

RetailMind AI uses historical retail transaction data, processed analytical datasets, customer segmentation outputs, forecasting results, and synthetic inventory inputs.

The project stores data in Parquet, CSV, and JSON formats.

### Data directory structure

```text
data/
├── raw/
│   └── uci/
├── processed/
│   ├── retail_transactions.parquet
│   ├── retail_transactions_deduplicated.parquet
│   ├── customer_segments.parquet
│   ├── forecast_based_inventory_recommendations.csv
│   └── inventory_optimization_results.csv
├── synthetic/
│   └── inventory_data.csv
├── knowledge_base/
│   └── retail_policy.txt
└── vector_db/
```

## 2. Source Dataset

**Dataset:** UCI Online Retail II

The dataset contains historical transactions from a UK-based online retail business.

| Attribute | Description |
|---|---|
| Source | UCI Machine Learning Repository |
| Original format | Excel |
| Original records | 1,067,371 |
| Original columns | 8 |
| Historical period | December 2009 – December 2011 |
| Data type | Historical retail transactions |

The original dataset is cleaned and transformed before being used for analytics and machine learning.

## 3. Processed Retail Transactions

### File: `retail_transactions.parquet`

| Property | Value |
|---|---|
| Format | Parquet |
| Rows | 1,041,670 |
| Columns | 13 |
| Purpose | Cleaned transaction dataset before exact duplicate removal |

### File: `retail_transactions_deduplicated.parquet`

| Property | Value |
|---|---|
| Format | Parquet |
| Rows | 1,007,913 |
| Columns | 13 |
| Purpose | Deduplicated transaction dataset used for downstream analysis |

### Column definitions

| Column | Data Type | Description |
|---|---|---|
| `invoice_id` | String | Unique invoice identifier |
| `stock_code` | String | Product identifier |
| `description` | String | Product description |
| `quantity` | Integer | Number of units purchased |
| `invoice_datetime` | Datetime | Date and time of the transaction |
| `unit_price` | Float | Price per product unit |
| `customer_id` | Nullable Integer | Customer identifier; missing for some transactions |
| `country` | String | Customer's country |
| `revenue` | Float | Transaction line value, calculated as quantity × unit price |
| `year` | Integer | Transaction year |
| `month` | Integer | Transaction month |
| `day` | Integer | Day of the month |
| `day_of_week` | Integer | Day of the week, where Monday = 0 |

### Important data-processing rules

- Missing invoice IDs, stock codes, dates, quantities, and unit prices are removed.
- Cancelled invoices are excluded.
- Transactions with non-positive quantities or unit prices are excluded.
- Invoice and product identifiers are preserved as strings.
- Revenue is calculated at transaction-line level.
- Exact duplicate records are removed in the deduplicated dataset.

**Note:** The two transaction files represent different processing stages. Use the deduplicated dataset for analysis that requires exact duplicate removal.

## 4. Customer Segmentation Dataset

### File: `customer_segments.parquet`

| Property | Value |
|---|---|
| Format | Parquet |
| Rows | 5,861 |
| Columns | 6 |
| Purpose | Customer-level RFM analysis and clustering |

### Column definitions

| Column | Data Type | Description |
|---|---|---|
| `customer_id` | Nullable Integer | Customer identifier |
| `recency` | Integer | Days since the customer's most recent purchase |
| `frequency` | Integer | Number of unique invoices associated with the customer |
| `monetary` | Float | Total monetary value of the customer's purchases |
| `cluster` | Integer | K-Means cluster assignment |
| `customer_segment` | String | Business-oriented customer segment label |

### Customer segments

The clustering output is mapped into four business-oriented groups:

| Segment | Description |
|---|---|
| High-Value Loyal Customers | Customers with strong monetary contribution and valuable purchasing activity |
| At-Risk Valuable | Previously valuable customers who may require retention attention |
| Recent Developing | Customers showing relatively recent purchasing activity with potential to grow |
| Inactive Low-Value | Customers with comparatively low historical value and limited recent activity |

### Segmentation methodology

1. Calculate Recency, Frequency, and Monetary features.
2. Apply log transformation to reduce skewness.
3. Standardize the transformed features.
4. Apply K-Means clustering.
5. Interpret clusters and assign business-friendly labels.

The reference date used for RFM calculations is 10 December 2011.

Customer-level analysis excludes transactions without an identified customer ID.

## 5. Forecast-Based Inventory Recommendations

### File: `forecast_based_inventory_recommendations.csv`

| Property | Value |
|---|---|
| Format | CSV |
| Rows | 5 |
| Columns | 12 |
| Purpose | Forecast-driven inventory replenishment recommendations |

### Column definitions

| Column | Data Type | Description |
|---|---|---|
| `stock_code` | String | Product identifier |
| `product_name` | String | Product description |
| `current_stock` | Integer | Current simulated stock quantity |
| `supplier_lead_time_days` | Integer | Supplier delivery lead time in days |
| `forecast_lead_time_demand` | Float | Forecast demand during supplier lead time |
| `safety_stock` | Float | Additional stock buffer for demand uncertainty |
| `forecast_reorder_point` | Float | Stock threshold based on forecast demand and safety stock |
| `forecast_target_stock` | Float | Target stock level |
| `forecast_reorder_status` | String | Forecast-based stock status |
| `forecast_order_qty` | Integer | Recommended replenishment quantity |
| `unit_cost` | Float | Simulated cost per product unit |
| `forecast_order_cost` | Float | Estimated cost of the recommended order |

### Business logic

The forecast-based replenishment workflow uses:

- Forecast daily demand.
- Supplier lead time.
- Safety stock.
- Forecast reorder point.
- Target inventory level.

The recommendation indicates whether a product requires replenishment and estimates the required order quantity and cost.

## 6. Inventory Optimization Results

### File: `inventory_optimization_results.csv`

| Property | Value |
|---|---|
| Format | CSV |
| Rows | 5 |
| Columns | 18 |
| Purpose | Inventory analysis using demand and supplier parameters |

### Column definitions

| Column | Data Type | Description |
|---|---|---|
| `stock_code` | String | Product identifier |
| `product_name` | String | Product description |
| `current_stock` | Integer | Current simulated inventory |
| `supplier_lead_time_days` | Integer | Supplier delivery lead time |
| `minimum_order_quantity` | Integer | Minimum permitted order quantity |
| `unit_cost` | Float | Cost per product unit |
| `average_weekly_demand` | Float | Average weekly product demand |
| `average_daily_demand` | Float | Average daily product demand |
| `daily_demand_std` | Float | Standard deviation of daily demand |
| `safety_stock` | Float | Buffer stock for demand uncertainty |
| `lead_time_demand` | Float | Expected demand during supplier lead time |
| `reorder_point` | Float | Stock level at which replenishment is needed |
| `target_stock` | Float | Desired inventory level |
| `reorder_status` | String | Current inventory status |
| `suggested_order_qty` | Integer | Suggested order quantity |
| `stock_cover_days` | Float | Estimated days of stock coverage |
| `coverage_gap_days` | Float | Difference between stock coverage and the planning horizon |
| `estimated_order_cost` | Float | Estimated replenishment cost |

### Inventory formulas

Average daily demand:

```text
Average Daily Demand = Average Weekly Demand / 7
```

Safety stock:

```text
Safety Stock = 1.65 × Daily Demand Standard Deviation
               × √Supplier Lead Time
```

Lead-time demand:

```text
Lead-Time Demand = Average Daily Demand
                   × Supplier Lead Time
```

Reorder point:

```text
Reorder Point = Lead-Time Demand + Safety Stock
```

Stock coverage:

```text
Stock Cover Days = Current Stock / Average Daily Demand
```

The inventory optimization calculations use synthetic demonstration inputs.

## 7. Synthetic Inventory Input Dataset

### File: `inventory_data.csv`

| Property | Value |
|---|---|
| Format | CSV |
| Rows | 5 |
| Columns | 7 |
| Purpose | Input parameters for inventory optimization |

### Column definitions

| Column | Data Type | Description |
|---|---|---|
| `stock_code` | String | Product identifier |
| `product_name` | String | Product description |
| `current_stock` | Integer | Simulated current inventory |
| `supplier_lead_time_days` | Integer | Simulated supplier lead time |
| `minimum_order_quantity` | Integer | Minimum order quantity |
| `unit_cost` | Float | Simulated product unit cost |
| `average_weekly_demand` | Float | Historical or demonstration weekly demand input |

**Important:** Inventory stock, supplier parameters, and costs are synthetic demonstration inputs. They do not represent verified live supplier or warehouse records.

## 8. Forecasting Reports

Forecasting outputs are stored under `reports/forecasting/`.

| File | Description |
|---|---|
| `validated_model_leaderboard.csv` | Model performance comparison and selected models |
| `rolling_validation_results.csv` | Results from expanding rolling-origin validation |
| `inventory_risk_assessment.csv` | Inventory risk assessment output |
| `procurement_summary.csv` | Procurement summary and estimated order information |

The forecasting pipeline evaluates ARIMA, SARIMA, and Naive baseline models.

Model evaluation metrics include:

- MAE — Mean Absolute Error.
- RMSE — Root Mean Squared Error.
- WAPE — Weighted Absolute Percentage Error.

Lower WAPE indicates better relative forecast accuracy.

Validation uses four expanding rolling-origin windows, each covering eight weeks.

## 9. Data Quality and Business Metric Definitions

| Metric | Definition |
|---|---|
| Merchandise Sales Value | Sum of transaction-line revenue for the selected merchandise records |
| Invoice Count | Number of unique invoice identifiers |
| Product Count | Number of unique stock codes |
| Identified Customers | Number of unique non-null customer identifiers |
| Recency | Days since the customer's latest purchase relative to the RFM reference date |
| Frequency | Number of unique invoices per customer |
| Monetary | Total transaction value per customer |
| MAE | Average absolute difference between actual and predicted values |
| RMSE | Square root of the average squared prediction error |
| WAPE | Sum of absolute errors divided by the sum of actual values, expressed as a percentage |

### Important interpretation notes

- Merchandise sales value is not verified accounting revenue or profit.
- Customer IDs are missing for a portion of the historical transactions.
- Customer segmentation represents identified customers only.
- December 2011 is a partial month.
- Forecast validation results do not guarantee future accuracy.
- Inventory outputs are based on synthetic demonstration parameters.

## 10. Knowledge Base and Vector Database

| Location | Purpose |
|---|---|
| `data/knowledge_base/retail_policy.txt` | Source knowledge document |
| `data/vector_db/` | Persistent ChromaDB vector storage |

The RAG pipeline uses Sentence Transformers with `all-MiniLM-L6-v2` to generate 384-dimensional embeddings.

The vector database stores document representations for similarity-based retrieval.

The vector database is generated locally and excluded from Git version control. It can be rebuilt from the knowledge-base documents.

---

**RetailMind AI Data Dictionary**

This document describes the current project datasets, their schemas, business meanings, and important limitations.
