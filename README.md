# Config-Driven Data Engineering Pipeline with Airflow, Pandas, and Superset

## Overview

This project demonstrates a **config-driven data engineering pipeline** that ingests raw e-commerce data, processes it through a multi-layer warehouse architecture, and exposes analytical datasets for visualization dashboards.

The pipeline is orchestrated using Apache Airflow and uses Python (pandas) for all data transformations. The system follows a structured **Raw → Staging → Marts architecture** and produces analytical tables designed for BI dashboards in Apache Superset.

The objective of the project is to demonstrate **mid-level data engineering concepts** including:

* Config-driven pipelines
* Modular pipeline architecture
* Batch processing
* Incremental loading
* Dimensional data modeling
* Data mart creation
* BI-ready analytics datasets

---

# Architecture

The system follows a layered data warehouse design.

```
CSV Data Sources
        │
        ▼
RAW Layer (PostgreSQL)
        │
        ▼
STAGING Layer (Deduplication / Cleaning)
        │
        ▼
Dimension Pipelines (SCD Type 1)
        │
        ▼
Fact Table Pipeline
        │
        ▼
Analytics Data Marts
        │
        ▼
Apache Superset Dashboards
```

---

# Tech Stack

| Component        | Technology      |
| ---------------- | --------------- |
| Orchestration    | Apache Airflow  |
| Data Processing  | Python + Pandas |
| Database         | PostgreSQL      |
| Visualization    | Apache Superset |
| Configuration    | YAML            |
| Containerization | Docker          |

---

# Warehouse Layers

## Raw Layer

Stores ingested source datasets exactly as received.

Schemas used:

```
raw
```

Datasets:

* orders
* customers
* products
* order_items
* order_payments
* order_reviews
* sellers
* geolocation

---

## Staging Layer

Purpose:

* Data cleaning
* Deduplication
* Schema normalization

Example transformation:

```
Remove duplicate order records
Standardize column names
Validate timestamps
```

Schema:

```
staging
```

---

## Marts Layer

The marts layer contains **dimensional models optimized for analytics queries**.

Schema:

```
marts
```

### Dimension Tables

* dim_customers
* dim_products
* dim_sellers
* dim_geolocation

These are implemented using **Slowly Changing Dimension Type 1 (SCD1)**.

SCD1 behavior:

```
existing values are overwritten
no historical versioning
```

---

### Fact Tables

Primary fact table:

```
fact_orders
```

This table aggregates information from multiple staging tables:

* orders
* order_items
* order_payments
* order_reviews

Metrics included:

* total_items
* total_price
* payment_value
* review_score

---

### Analytics Data Marts

The project builds analytical tables specifically designed for BI tools.

```
sales_monthly
category_sales
state_revenue
```

These tables support dashboards and charts in Apache Superset.

---

# Pipeline Framework

The project implements a **modular pipeline framework** consisting of:

```
BaseExtractor
BaseTransformer
BaseLoader
BasePipeline
```

Pipeline behavior is controlled through **YAML configuration files**, allowing the same framework to execute multiple pipelines.

Example configuration:

```
pipeline_name: fact_orders_pipeline
source_tables:
  orders: staging.orders
  items: staging.order_items
target_table: marts.fact_orders
batch_size: 1000
```

---

# Incremental Processing

Incremental loads are implemented using a watermark table.

Table:

```
metadata.pipeline_state
```

Structure:

```
pipeline_name
last_success_at
```

Pipeline logic:

```
1 read last_success_at
2 extract new records
3 transform using pandas
4 load results into marts
5 update watermark
```

---

# Batch Processing

Pipelines process data in batches to ensure scalability.

Example:

```
batch_size: 1000
```

Advantages:

* reduced memory usage
* improved fault tolerance
* scalable for large datasets

---

# Airflow Orchestration

Each dataset pipeline is triggered using an Airflow DAG.

Example DAGs:

```
orders_staging_pipeline
dim_customers_pipeline
dim_products_pipeline
fact_orders_pipeline
sales_mart_pipeline
```

Airflow manages:

* scheduling
* retries
* logging
* pipeline monitoring

---

# Visualization Layer

Dashboards are built using Apache Superset.

Example charts:

1. Monthly Revenue Trend
2. Top Product Categories
3. Revenue by State

Superset queries the analytics marts directly, ensuring fast dashboard performance.

---

# Skills Demonstrated

This project demonstrates the following data engineering skills:

* Airflow pipeline orchestration
* Python data transformation using pandas
* Config-driven ETL architecture
* Incremental processing
* Batch data processing
* Dimensional modeling
* Data mart design
* BI integration with Superset

---

# Future Improvements

Possible extensions include:

* implementing SCD Type 1 dimensions
* adding automated data validation tests
* implementing data quality checks
* deploying pipelines in a cloud environment
* integrating with streaming pipelines

---

# Author

Data Engineering Project
Built for demonstrating **mid-level data engineering pipeline design and analytics architecture**.
