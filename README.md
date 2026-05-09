# FMCG Medallion Architecture

[![Databricks](https://img.shields.io/badge/Databricks-Lakehouse-FF3621?logo=databricks)](https://databricks.com)
[![Delta Lake](https://img.shields.io/badge/Delta-Lake-00ADD8?logo=delta)](https://delta.io)
[![Unity Catalog](https://img.shields.io/badge/Unity-Catalog-FF3621)](https://databricks.com/product/unity-catalog)

## 🎯 Overview

This repository contains the complete data warehouse schema for an **FMCG (Fast-Moving Consumer Goods)** analytics platform built using the **Medallion Architecture** pattern on Databricks.

The architecture implements a three-tier data lakehouse approach: Bronze (raw), Silver (cleansed), and Gold (business-ready) layers, enabling scalable, reliable, and governed data analytics.

## 🏗️ Architecture

### Medallion Architecture Layers

```
┌─────────────────────────────────────────────────────────────┐
│                     DATA SOURCES                             │
│  (CSV, JSON, APIs, Databases, Streaming)                    │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  🥉 BRONZE LAYER - Raw Data                                 │
│  • Ingestion zone with minimal transformation               │
│  • Preserves data lineage and history                       │
│  • Tables: customers, products, orders, gross_price         │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  🥈 SILVER LAYER - Cleansed & Validated                    │
│  • Data quality checks and standardization                  │
│  • Deduplication and error handling                         │
│  • Tables: customers, products, orders, gross_price         │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│  🥇 GOLD LAYER - Business-Ready Analytics                  │
│  • Star schema dimensional model                            │
│  • Aggregated and enriched for BI/ML                        │
│  • Dimensions: customers, products, date, gross_price       │
│  • Facts: orders                                            │
│  • Views: fact_orders_enriched                              │
└─────────────────────────────────────────────────────────────┘
```

## 📁 Repository Structure

```
FMCG-Medallion-Architecture/
├── README.md                           # This file
├── bronze/
│   └── ddl/                           # Bronze layer DDL scripts
│       ├── customers.sql
│       ├── products.sql
│       ├── orders.sql
│       ├── gross_price.sql
│       └── staging_orders.sql
├── silver/
│   └── ddl/                           # Silver layer DDL scripts
│       ├── customers.sql
│       ├── products.sql
│       ├── orders.sql
│       └── gross_price.sql
├── gold/
│   └── ddl/                           # Gold layer DDL scripts
│       ├── dim_customers.sql
│       ├── dim_products.sql
│       ├── dim_date.sql
│       ├── dim_gross_price.sql
│       ├── fact_orders.sql
│       └── vw_fact_orders_enriched.sql
├── notebooks/
│   ├── 1_dimension_processing/        # Dimension table ETL notebooks
│   ├── 2_fact_processing/             # Fact table ETL notebooks
│   └── 3_views/                       # View creation notebooks
└── docs/
    └── architecture.md                 # Detailed architecture documentation
```

## 🥉 Bronze Layer Tables

### 1. customers
- **Purpose:** Raw customer master data
- **Key Fields:** customer_id, customer_name, city
- **Metadata:** read_timestamp, file_name, file_size

### 2. products
- **Purpose:** Raw product catalog
- **Key Fields:** product_id, product_name, category
- **Metadata:** read_timestamp, file_name, file_size

### 3. orders
- **Purpose:** Raw order transactions
- **Key Fields:** order_id, customer_code, product_code, order_date, quantity
- **Metadata:** read_timestamp, file_name, file_size

### 4. gross_price
- **Purpose:** Raw pricing information
- **Key Fields:** product_code, fiscal_year, gross_price
- **Metadata:** read_timestamp, file_name, file_size

### 5. staging_orders
- **Purpose:** Temporary staging for order ingestion
- **Usage:** CDC and incremental load processing

## 🥈 Silver Layer Tables

### Transformation Applied:
- ✅ Data type standardization
- ✅ Null value handling
- ✅ Duplicate removal
- ✅ Data quality checks
- ✅ Format normalization

Tables mirror bronze structure with cleansed data:
- `customers` - Validated customer records
- `products` - Standardized product information
- `orders` - Cleansed order transactions
- `gross_price` - Validated pricing data

## 🥇 Gold Layer - Star Schema

### Dimension Tables

#### dim_customers
- **Type:** Dimension (SCD Type 1)
- **Key:** customer_code
- **Attributes:** customer_name, city, market, platform, channel

#### dim_products
- **Type:** Dimension with Hierarchy
- **Key:** product_code
- **Attributes:** product_name, division, segment, category, variant

#### dim_date
- **Type:** Date Dimension
- **Key:** date
- **Attributes:** year, month, month_name, quarter, fiscal_year

#### dim_gross_price
- **Type:** Dimension
- **Key:** product_code, fiscal_year
- **Attributes:** gross_price

### Fact Tables

#### fact_orders
- **Type:** Transaction Fact Table
- **Grain:** One row per order line
- **Measures:** 
  - quantity (order quantity)
  - gross_price (unit price)
  - total_amount_inr (extended amount)
- **Foreign Keys:**
  - date → dim_date
  - customer_code → dim_customers
  - product_code → dim_products

### Views

#### vw_fact_orders_enriched
- **Purpose:** Enriched fact view with all dimension attributes
- **Joins:** Pre-joined with all dimension tables
- **Use Case:** Simplified querying for BI tools and dashboards

## 🔑 Key Features

- ✅ **Delta Lake Format** - ACID transactions, time travel, schema evolution
- ✅ **Change Data Feed** - Enables CDC and incremental processing
- ✅ **Deletion Vectors** - Efficient row-level deletes
- ✅ **Unity Catalog** - Centralized governance and access control
- ✅ **Star Schema** - Optimized for analytical queries
- ✅ **Liquid Clustering** - Performance optimization (where applicable)
- ✅ **Z-Ordering** - Data skipping and query optimization

## 🚀 Deployment Guide

### Prerequisites

- Databricks Workspace (AWS/Azure/GCP)
- Databricks Runtime 13.3 LTS or higher
- Unity Catalog enabled
- Appropriate permissions to create catalogs and schemas

### Step 1: Create Catalog and Schemas

```sql
-- Create the FMCG catalog
CREATE CATALOG IF NOT EXISTS fmcg;

USE CATALOG fmcg;

-- Create schemas for each layer
CREATE SCHEMA IF NOT EXISTS bronze
  COMMENT 'Bronze layer - Raw data from source systems';

CREATE SCHEMA IF NOT EXISTS silver
  COMMENT 'Silver layer - Cleansed and validated data';

CREATE SCHEMA IF NOT EXISTS gold
  COMMENT 'Gold layer - Business-ready dimensional model';
```

### Step 2: Deploy Bronze Layer

```bash
# Navigate to bronze DDL directory
cd bronze/ddl/

# Execute DDL scripts
for file in *.sql; do
  echo "Deploying $file..."
  databricks sql execute --file "$file"
done
```

### Step 3: Deploy Silver Layer

```bash
cd ../../silver/ddl/

for file in *.sql; do
  echo "Deploying $file..."
  databricks sql execute --file "$file"
done
```

### Step 4: Deploy Gold Layer

```bash
cd ../../gold/ddl/

# Deploy in order: dimensions first, then facts, then views
for file in dim_*.sql; do
  echo "Deploying $file..."
  databricks sql execute --file "$file"
done

echo "Deploying fact_orders.sql..."
databricks sql execute --file fact_orders.sql

echo "Deploying vw_fact_orders_enriched.sql..."
databricks sql execute --file vw_fact_orders_enriched.sql
```

## 📊 Analytics Use Cases

The Gold layer supports various analytics scenarios:

### Revenue Analysis
```sql
SELECT 
  product,
  SUM(total_amount_inr) as total_revenue
FROM fmcg.gold.vw_fact_orders_enriched
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 10;
```

### Trend Analysis
```sql
SELECT 
  year,
  month,
  SUM(total_amount_inr) as monthly_revenue
FROM fmcg.gold.vw_fact_orders_enriched
GROUP BY year, month
ORDER BY year, month;
```

### Customer Segmentation
```sql
SELECT 
  market,
  platform,
  channel,
  COUNT(DISTINCT customer_code) as customer_count,
  SUM(total_amount_inr) as total_revenue
FROM fmcg.gold.vw_fact_orders_enriched
GROUP BY market, platform, channel;
```

### Product Performance
```sql
SELECT 
  division,
  segment,
  category,
  SUM(quantity) as units_sold,
  SUM(total_amount_inr) as revenue
FROM fmcg.gold.vw_fact_orders_enriched
GROUP BY division, segment, category;
```

## 🔧 Technology Stack

| Component | Technology |
|-----------|------------|
| **Platform** | Databricks Lakehouse |
| **Storage Format** | Delta Lake 2.4+ |
| **Catalog** | Unity Catalog |
| **Compute** | SQL Warehouses / Spark Clusters |
| **Languages** | SQL, PySpark |
| **Orchestration** | Databricks Workflows |
| **BI Tools** | Databricks SQL, Power BI, Tableau |

## 📈 Performance Optimizations

### Implemented Optimizations:

1. **Partitioning**
   - Fact tables partitioned by date
   - Reduces data scan during queries

2. **Z-Ordering**
   - Applied on frequently filtered columns
   - Improves data skipping

3. **Statistics**
   - Auto-generated for query optimization
   - Enables cost-based optimization

4. **Caching**
   - Delta cache for frequently accessed tables
   - Photon engine for accelerated queries

## 🔐 Security & Governance

### Unity Catalog Features:

- ✅ **Row-Level Security** - Filter data based on user attributes
- ✅ **Column-Level Security** - Mask sensitive columns
- ✅ **Data Lineage** - Track data flow across layers
- ✅ **Audit Logging** - Monitor data access patterns
- ✅ **Fine-Grained Access Control** - Grant permissions at table/column level

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Contact

**Author:** Sarthak Sharma  
**GitHub:** [@Sarthakkk16](https://github.com/Sarthakkk16)  

For questions or support, please open an issue in this repository.

## 🙏 Acknowledgments

- Databricks for the Lakehouse platform
- Delta Lake community for the open-source storage layer
- FMCG industry for inspiring this data model

---

**Last Updated:** May 9, 2026  
**Version:** 1.0.0  
**Databricks Runtime:** 13.3 LTS or higher
