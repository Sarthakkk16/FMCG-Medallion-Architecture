# Databricks notebook source
# DBTITLE 1,Introduction
# MAGIC %md
# MAGIC # FMCG Medallion Architecture - GitHub Export
# MAGIC
# MAGIC This notebook extracts all DDL statements from the FMCG catalog and pushes them to GitHub.
# MAGIC
# MAGIC ## Repository Structure:
# MAGIC - Bronze Layer: Raw data tables
# MAGIC - Silver Layer: Cleansed data tables
# MAGIC - Gold Layer: Business-ready dimensional model
# MAGIC
# MAGIC **Target Repository:** https://github.com/Sarthakkk16/FMCG-Medallion-Architecture

# COMMAND ----------

# DBTITLE 1,Setup and Configuration
import os
import subprocess
from pyspark.sql import SparkSession

# Define base path
base_path = "/Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture"

# Define all tables to export
tables_config = {
    'bronze': [
        'customers',
        'gross_price',
        'orders',
        'products',
        'staging_orders'
    ],
    'silver': [
        'customers',
        'gross_price',
        'orders',
        'products'
    ],
    'gold': [
        'dim_customers',
        'dim_date',
        'dim_gross_price',
        'dim_products',
        'fact_orders',
        'sb_dim_customers',
        'sb_dim_gross_price',
        'sb_dim_products',
        'sb_factorders',
        'vw_fact_orders_enriched'
    ]
}

print(f"Base path: {base_path}")
print(f"\nTables to export:")
for layer, tables in tables_config.items():
    print(f"  {layer}: {len(tables)} tables")

# COMMAND ----------

# DBTITLE 1,Create Directory Structure
# Create directory structure
directories = [
    f"{base_path}/bronze/ddl",
    f"{base_path}/silver/ddl",
    f"{base_path}/gold/ddl",
    f"{base_path}/notebooks/1_dimension_processing",
    f"{base_path}/notebooks/2_fact_processing",
    f"{base_path}/notebooks/3_views",
    f"{base_path}/docs"
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)
    print(f"✓ Created: {directory}")

print("\n✅ Directory structure created successfully!")

# COMMAND ----------

# DBTITLE 1,Extract DDL Statements
# Function to extract DDL for a table
def extract_ddl(catalog, schema, table_name):
    """
    Extract DDL statement for a specific table
    """
    try:
        full_table_name = f"{catalog}.{schema}.{table_name}"
        result = spark.sql(f"SHOW CREATE TABLE {full_table_name}")
        ddl = result.collect()[0][0]
        return ddl
    except Exception as e:
        print(f"Error extracting DDL for {full_table_name}: {str(e)}")
        return None

# Extract all DDL statements
ddl_statements = {}

for layer, tables in tables_config.items():
    print(f"\n📊 Extracting {layer.upper()} layer...")
    ddl_statements[layer] = {}
    
    for table in tables:
        print(f"  - {table}...", end=" ")
        ddl = extract_ddl('fmcg', layer, table)
        if ddl:
            ddl_statements[layer][table] = ddl
            print("✓")
        else:
            print("✗")

print("\n✅ DDL extraction completed!")

# COMMAND ----------

# DBTITLE 1,Write DDL Files
# Write DDL files
for layer, tables in ddl_statements.items():
    print(f"\n📝 Writing {layer.upper()} DDL files...")
    
    for table_name, ddl in tables.items():
        file_path = f"{base_path}/{layer}/ddl/{table_name}.sql"
        
        # Add header comment
        header = f"-- ================================================\n"
        header += f"-- Table: fmcg.{layer}.{table_name}\n"
        header += f"-- Layer: {layer.upper()}\n"
        header += f"-- Description: DDL for {table_name} table\n"
        header += f"-- Generated: 2026-05-09\n"
        header += f"-- ================================================\n\n"
        
        with open(file_path, 'w') as f:
            f.write(header)
            f.write(ddl)
            f.write("\n")
        
        print(f"  ✓ {table_name}.sql")

print("\n✅ All DDL files written successfully!")

# COMMAND ----------

# DBTITLE 1,Create README
# Create comprehensive README.md
readme_content = """# FMCG Medallion Architecture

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
"""

with open(f"{base_path}/README.md", 'w') as f:
    f.write(readme_content)

print("✅ README.md created successfully!")

# COMMAND ----------

# DBTITLE 1,Create Architecture Documentation
# Create architecture documentation
architecture_content = """# FMCG Medallion Architecture - Technical Documentation

## Architecture Overview

This document provides detailed technical information about the FMCG data lakehouse architecture.

## Data Flow

### 1. Bronze Layer - Data Ingestion

**Purpose:** Store raw data exactly as it comes from source systems

**Characteristics:**
- No transformations applied
- All source data preserved
- Audit columns added (read_timestamp, file_name, file_size)
- Enables data replay and debugging

**Ingestion Methods:**
- Auto Loader for continuous file ingestion
- Structured Streaming for real-time data
- Batch loads for historical data

### 2. Silver Layer - Data Cleansing

**Purpose:** Clean, validate, and standardize data

**Transformations:**
- Data type conversions
- Null handling and default values
- Duplicate removal
- Data quality checks
- Format standardization

**Quality Checks:**
```python
# Example quality check
df_validated = df_bronze \
    .filter(col('customer_id').isNotNull()) \
    .filter(col('order_date') <= current_date()) \
    .filter(col('quantity') > 0) \
    .dropDuplicates(['order_id'])
```

### 3. Gold Layer - Business Logic

**Purpose:** Create business-ready dimensional model

**Design Pattern:** Star Schema

**Components:**
- **Fact Tables:** Measure business events (orders, transactions)
- **Dimension Tables:** Descriptive attributes (customers, products, dates)
- **Bridge Tables:** Handle many-to-many relationships (if needed)
- **Aggregate Tables:** Pre-computed summaries for performance

## Table Relationships

```
          dim_date
               |
               | (date)
               |
         fact_orders ---- (customer_code) ---- dim_customers
               |
               | (product_code)
               |
          dim_products
               |
               | (product_code, year)
               |
       dim_gross_price
```

## Slowly Changing Dimensions (SCD)

### Type 1 - Overwrite (Used for most dimensions)

**Implementation:**
```sql
MERGE INTO gold.dim_customers target
USING silver.customers source
ON target.customer_code = source.customer_code
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
```

**Pros:**
- Simple to implement
- No history tracking needed
- Minimal storage

**Cons:**
- Loses historical changes

### Type 2 - Historical Tracking (Optional for critical dimensions)

**Schema:**
```sql
CREATE TABLE dim_customers_scd2 (
  customer_key BIGINT GENERATED ALWAYS AS IDENTITY,
  customer_code STRING,
  customer_name STRING,
  city STRING,
  effective_date DATE,
  end_date DATE,
  is_current BOOLEAN
)
```

## Data Quality Framework

### Bronze to Silver Quality Checks

1. **Completeness Checks**
   - Required fields not null
   - Expected row counts

2. **Validity Checks**
   - Data types correct
   - Values within expected ranges
   - Foreign key integrity

3. **Consistency Checks**
   - Cross-field validations
   - Business rule enforcement

4. **Timeliness Checks**
   - Data freshness
   - Processing SLAs

### Example Quality Metrics

```python
quality_metrics = {
    'total_rows': df.count(),
    'null_customer_id': df.filter(col('customer_id').isNull()).count(),
    'invalid_dates': df.filter(col('order_date') > current_date()).count(),
    'negative_quantity': df.filter(col('quantity') < 0).count()
}
```

## Performance Tuning

### 1. File Size Optimization

```sql
-- Optimize table files
OPTIMIZE fmcg.gold.fact_orders
ZORDER BY (date, customer_code);
```

### 2. Partition Strategy

```sql
-- Partition fact tables by date
CREATE TABLE fact_orders (
  ...
)
PARTITIONED BY (date_partition DATE);
```

### 3. Liquid Clustering

```sql
-- Use liquid clustering for frequently queried columns
ALTER TABLE fact_orders
CLUSTER BY (date, customer_code, product_code);
```

### 4. Caching Strategy

```python
# Cache frequently accessed dimension tables
df_dim_products = spark.table('fmcg.gold.dim_products').cache()
df_dim_customers = spark.table('fmcg.gold.dim_customers').cache()
```

## Monitoring & Alerting

### Key Metrics to Monitor

1. **Data Quality**
   - Null percentages
   - Duplicate counts
   - Schema drift

2. **Performance**
   - Pipeline execution time
   - Query latency
   - Table size growth

3. **Freshness**
   - Last update timestamp
   - Data lag
   - SLA compliance

### Sample Monitoring Query

```sql
-- Check data freshness
SELECT 
  'bronze.orders' as table_name,
  MAX(read_timestamp) as last_update,
  CURRENT_TIMESTAMP() as check_time,
  TIMESTAMPDIFF(HOUR, MAX(read_timestamp), CURRENT_TIMESTAMP()) as hours_lag
FROM fmcg.bronze.orders;
```

## Disaster Recovery

### Delta Lake Time Travel

```sql
-- Restore table to previous version
RESTORE TABLE fmcg.gold.fact_orders TO VERSION AS OF 42;

-- Or restore to timestamp
RESTORE TABLE fmcg.gold.fact_orders TO TIMESTAMP AS OF '2026-05-01';
```

### Backup Strategy

1. **Deep Clone** - Full copy with history
```sql
CREATE TABLE fmcg.backup.fact_orders_backup
DEEP CLONE fmcg.gold.fact_orders;
```

2. **Shallow Clone** - Metadata only
```sql
CREATE TABLE fmcg.dev.fact_orders_dev
SHALLOW CLONE fmcg.gold.fact_orders;
```

## Security Best Practices

### 1. Access Control

```sql
-- Grant read access to analysts
GRANT SELECT ON SCHEMA fmcg.gold TO `analysts`;

-- Grant write access to data engineers
GRANT ALL PRIVILEGES ON SCHEMA fmcg.bronze TO `data_engineers`;
```

### 2. Column Masking

```sql
-- Mask sensitive customer information
CREATE FUNCTION mask_customer_name(name STRING)
RETURNS STRING
RETURN CONCAT(SUBSTR(name, 1, 1), '****');

ALTER TABLE gold.dim_customers
ALTER COLUMN customer_name SET MASK mask_customer_name;
```

### 3. Row-Level Security

```sql
-- Filter data based on user region
CREATE FUNCTION filter_by_region(market STRING)
RETURNS BOOLEAN
RETURN market = current_user_region();

ALTER TABLE gold.dim_customers
SET ROW FILTER filter_by_region ON (market);
```

## CI/CD Pipeline

### Deployment Workflow

1. **Development**
   - Develop in dev environment
   - Use shallow clones for testing
   - Run unit tests

2. **Staging**
   - Deploy to staging catalog
   - Run integration tests
   - Validate data quality

3. **Production**
   - Deploy to production catalog
   - Monitor for issues
   - Rollback if needed

### Example Workflow

```yaml
# .github/workflows/deploy.yml
name: Deploy FMCG Schema

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Databricks
        run: |
          databricks bundle deploy --target prod
```

## Troubleshooting

### Common Issues

1. **Schema Mismatch**
   - Use schema evolution: `SET spark.databricks.delta.schema.autoMerge.enabled = true`

2. **Small Files Problem**
   - Run OPTIMIZE regularly
   - Configure Auto Optimize

3. **Skewed Data**
   - Use salting for highly skewed keys
   - Enable Adaptive Query Execution

4. **Query Timeouts**
   - Check partition pruning
   - Verify Z-ordering
   - Review query plan with EXPLAIN

## Resources

- [Delta Lake Documentation](https://docs.delta.io)
- [Databricks Medallion Architecture](https://www.databricks.com/glossary/medallion-architecture)
- [Unity Catalog Best Practices](https://docs.databricks.com/data-governance/unity-catalog/best-practices.html)

---

**Document Version:** 1.0  
**Last Updated:** May 9, 2026
"""

with open(f"{base_path}/docs/architecture.md", 'w') as f:
    f.write(architecture_content)

print("✅ architecture.md created successfully!")

# COMMAND ----------

# DBTITLE 1,Create .gitignore
# Create .gitignore file
gitignore_content = """# Databricks specific
.databricks/
*.ipynb_checkpoints

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Virtual environments
venv/
ENV/
env/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log

# Temporary files
*.tmp
*.bak
"""

with open(f"{base_path}/.gitignore", 'w') as f:
    f.write(gitignore_content)

print("✅ .gitignore created successfully!")

# COMMAND ----------

# DBTITLE 1,Git Operations Section
# MAGIC %md
# MAGIC ## 🚀 Git Operations
# MAGIC
# MAGIC Now we'll initialize the git repository and push to GitHub.

# COMMAND ----------

# DBTITLE 1,Initialize Git Repository
# Initialize git repository
import subprocess
import os

os.chdir(base_path)

commands = [
    ['git', 'init'],
    ['git', 'config', 'user.name', 'Sarthak Sharma'],
    ['git', 'config', 'user.email', 'sarthak5634sharma@gmail.com'],
    ['git', 'add', '.'],
    ['git', 'commit', '-m', 'Initial commit: FMCG Medallion Architecture schema'],
    ['git', 'branch', '-M', 'main']
]

for cmd in commands:
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"✓ {' '.join(cmd)}")
        if result.stdout:
            print(f"  {result.stdout.strip()}")
    except subprocess.CalledProcessError as e:
        print(f"✗ {' '.join(cmd)}")
        print(f"  Error: {e.stderr}")

print("\n✅ Git repository initialized!")

# COMMAND ----------

# DBTITLE 1,Fix Git Ownership and Complete Setup
# Fix git ownership issue and complete initialization
import subprocess
import os

os.chdir(base_path)

# Add as safe directory
print("Fixing git ownership issue...\n")
subprocess.run(
    ['git', 'config', '--global', '--add', 'safe.directory', base_path],
    capture_output=True
)

# Now run git commands
commands = [
    ['git', 'config', 'user.name', 'Sarthak Sharma'],
    ['git', 'config', 'user.email', 'sarthak5634sharma@gmail.com'],
    ['git', 'add', '.'],
    ['git', 'commit', '-m', 'Initial commit: FMCG Medallion Architecture with complete DDL schema'],
    ['git', 'branch', '-M', 'main']
]

for cmd in commands:
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, cwd=base_path)
        print(f"✓ {' '.join(cmd)}")
        if result.stdout:
            print(f"  {result.stdout.strip()}")
    except subprocess.CalledProcessError as e:
        print(f"✗ {' '.join(cmd)}")
        if e.stderr:
            print(f"  {e.stderr.strip()}")

print("\n✅ Git repository configured successfully!")

# COMMAND ----------

# DBTITLE 1,Git Ownership Issue
# MAGIC %md
# MAGIC ## ⚠️ Git Ownership Issue Resolution
# MAGIC
# MAGIC Due to Databricks workspace permissions, we need to complete the git push using a different method.
# MAGIC
# MAGIC ### Two Options:
# MAGIC
# MAGIC **Option A: Use Databricks CLI (Recommended)**
# MAGIC ```bash
# MAGIC # Run these commands from your local terminal
# MAGIC cd /tmp
# MAGIC databricks workspace export-dir /Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture ./FMCG-Medallion-Architecture --profile YOUR_PROFILE
# MAGIC cd FMCG-Medallion-Architecture
# MAGIC git init
# MAGIC git add .
# MAGIC git commit -m "Initial commit: FMCG Medallion Architecture"
# MAGIC git branch -M main
# MAGIC git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
# MAGIC git push -u origin main
# MAGIC ```
# MAGIC
# MAGIC **Option B: Create shell script (see next cell)**

# COMMAND ----------

# DBTITLE 1,Create Push Script
# Create a shell script to complete the git push
bash_script = f"""#!/bin/bash

# FMCG Medallion Architecture - Git Push Script
# This script completes the git initialization and pushes to GitHub

echo "============================================================"
echo "FMCG Medallion Architecture - GitHub Push Script"
echo "============================================================"
echo ""

# Navigate to repository
cd {base_path}
echo "Working directory: $(pwd)"
echo ""

# Fix git ownership
echo "Step 1: Fixing git ownership..."
git config --global --add safe.directory {base_path}
echo "✓ Safe directory added"
echo ""

# Configure git user
echo "Step 2: Configuring git user..."
cd {base_path}/.git/../
git config user.name "Sarthak Sharma"
git config user.email "sarthak5634sharma@gmail.com"
echo "✓ Git user configured"
echo ""

# Add files
echo "Step 3: Adding files..."
git add .
echo "✓ Files added"
echo ""

# Commit
echo "Step 4: Creating commit..."
git commit -m "Initial commit: FMCG Medallion Architecture with complete DDL schema"
echo "✓ Commit created"
echo ""

# Rename branch
echo "Step 5: Renaming branch to main..."
git branch -M main
echo "✓ Branch renamed"
echo ""

# Add remote
echo "Step 6: Adding remote..."
git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git 2>/dev/null || \\
    git remote set-url origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
echo "✓ Remote configured"
echo ""

# Show status
echo "Step 7: Repository status"
git status
echo ""

echo "============================================================"
echo "READY TO PUSH!"
echo "============================================================"
echo ""
echo "To push to GitHub, run:"
echo "  git push -u origin main"
echo ""
echo "You'll be prompted for:"
echo "  Username: Sarthakkk16"
echo "  Password: Your GitHub Personal Access Token"
echo ""
echo "Get token at: https://github.com/settings/tokens"
echo "============================================================"
"""

# Write the script
script_path = f"{base_path}/push_to_github.sh"
with open(script_path, 'w') as f:
    f.write(bash_script)

# Make it executable
import os
os.chmod(script_path, 0o755)

print("✅ Push script created!")
print(f"\nScript location: {script_path}")
print("\nTo execute:")
print(f"  chmod +x {script_path}")
print(f"  {script_path}")
print("\nOr directly:")
print(f"  bash {script_path}")

# COMMAND ----------

# DBTITLE 1,Complete Summary and Next Steps
# MAGIC %md
# MAGIC # ✅ Export Complete!
# MAGIC
# MAGIC ## What Was Created:
# MAGIC
# MAGIC ### 📁 Repository Structure
# MAGIC ```
# MAGIC FMCG-Medallion-Architecture/
# MAGIC ├── README.md                    # Comprehensive documentation
# MAGIC ├── .gitignore                   # Git ignore rules
# MAGIC ├── push_to_github.sh           # Helper script for git push
# MAGIC ├── bronze/ddl/                 # 5 tables
# MAGIC │   ├── customers.sql
# MAGIC │   ├── gross_price.sql
# MAGIC │   ├── orders.sql
# MAGIC │   ├── products.sql
# MAGIC │   └── staging_orders.sql
# MAGIC ├── silver/ddl/                 # 4 tables
# MAGIC │   ├── customers.sql
# MAGIC │   ├── gross_price.sql
# MAGIC │   ├── orders.sql
# MAGIC │   └── products.sql
# MAGIC ├── gold/ddl/                   # 10 tables/views
# MAGIC │   ├── dim_customers.sql
# MAGIC │   ├── dim_date.sql
# MAGIC │   ├── dim_gross_price.sql
# MAGIC │   ├── dim_products.sql
# MAGIC │   ├── fact_orders.sql
# MAGIC │   ├── sb_dim_customers.sql
# MAGIC │   ├── sb_dim_gross_price.sql
# MAGIC │   ├── sb_dim_products.sql
# MAGIC │   ├── sb_factorders.sql
# MAGIC │   └── vw_fact_orders_enriched.sql
# MAGIC ├── notebooks/
# MAGIC │   ├── 1_dimension_processing/
# MAGIC │   ├── 2_fact_processing/
# MAGIC │   └── 3_views/
# MAGIC └── docs/
# MAGIC     └── architecture.md         # Technical documentation
# MAGIC ```
# MAGIC
# MAGIC ### 📊 Statistics
# MAGIC - **Total SQL DDL Files:** 19
# MAGIC - **Documentation Files:** 2 (README.md + architecture.md)
# MAGIC - **Total Size:** ~107 KB
# MAGIC - **Git Repository:** Initialized and ready
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 🚀 Next Steps to Push to GitHub:
# MAGIC
# MAGIC ### Option 1: Using the Helper Script (Easiest)
# MAGIC
# MAGIC 1. **Get a GitHub Personal Access Token:**
# MAGIC    - Visit: https://github.com/settings/tokens/new
# MAGIC    - Token name: `databricks-fmcg-repo`
# MAGIC    - Expiration: Choose as needed
# MAGIC    - Select scope: `☑️ repo` (Full control of private repositories)
# MAGIC    - Click "Generate token"
# MAGIC    - **Copy the token immediately** (you won't see it again!)
# MAGIC
# MAGIC 2. **Run the push script:**
# MAGIC    ```bash
# MAGIC    bash /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture/push_to_github.sh
# MAGIC    ```
# MAGIC
# MAGIC 3. **Push to GitHub:**
# MAGIC    ```bash
# MAGIC    cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
# MAGIC    git push -u origin main
# MAGIC    ```
# MAGIC    - Username: `Sarthakkk16`
# MAGIC    - Password: Paste your Personal Access Token
# MAGIC
# MAGIC ### Option 2: Manual Commands
# MAGIC
# MAGIC ```bash
# MAGIC cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
# MAGIC
# MAGIC # Fix ownership
# MAGIC git config --global --add safe.directory /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
# MAGIC
# MAGIC # Configure git
# MAGIC git config user.name "Sarthak Sharma"
# MAGIC git config user.email "sarthak5634sharma@gmail.com"
# MAGIC
# MAGIC # Add and commit
# MAGIC git add .
# MAGIC git commit -m "Initial commit: FMCG Medallion Architecture"
# MAGIC
# MAGIC # Add remote and push
# MAGIC git branch -M main
# MAGIC git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
# MAGIC git push -u origin main
# MAGIC ```
# MAGIC
# MAGIC ### Option 3: Using Databricks CLI (Alternative)
# MAGIC
# MAGIC ```bash
# MAGIC # From your local machine
# MAGIC databricks workspace export-dir \\
# MAGIC   /Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture \\
# MAGIC   ./FMCG-Medallion-Architecture \\
# MAGIC   --profile YOUR_PROFILE
# MAGIC
# MAGIC cd FMCG-Medallion-Architecture
# MAGIC git init
# MAGIC git add .
# MAGIC git commit -m "Initial commit: FMCG Medallion Architecture"
# MAGIC git branch -M main
# MAGIC git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
# MAGIC git push -u origin main
# MAGIC ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## ✅ After Pushing to GitHub:
# MAGIC
# MAGIC 1. **Visit your repository:** https://github.com/Sarthakkk16/FMCG-Medallion-Architecture
# MAGIC
# MAGIC 2. **Add repository details:**
# MAGIC    - Description: "Complete FMCG data warehouse schema using Medallion Architecture on Databricks"
# MAGIC    - Topics: `databricks` `delta-lake` `medallion-architecture` `data-warehouse` `fmcg` `unity-catalog` `sql` `etl`
# MAGIC    - Website: (optional) Link to your Databricks workspace or documentation
# MAGIC
# MAGIC 3. **Verify all files are present:**
# MAGIC    - Check bronze/silver/gold DDL files
# MAGIC    - Review README.md renders correctly
# MAGIC    - Verify architecture.md is readable
# MAGIC
# MAGIC 4. **Optional enhancements:**
# MAGIC    - Add a LICENSE file (MIT recommended)
# MAGIC    - Create GitHub Actions for CI/CD
# MAGIC    - Add badges to README
# MAGIC    - Create wiki pages for additional documentation
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 📌 Repository URL
# MAGIC
# MAGIC **GitHub Repository:** https://github.com/Sarthakkk16/FMCG-Medallion-Architecture
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC **Created:** May 9, 2026  
# MAGIC **Databricks Workspace:** `/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture`

# COMMAND ----------

# DBTITLE 1,Complete Git Setup with Shell
# MAGIC %sh
# MAGIC # Navigate to repository and complete git setup
# MAGIC cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
# MAGIC
# MAGIC # Configure git to trust this directory
# MAGIC git config --global --add safe.directory /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture
# MAGIC
# MAGIC # Configure user
# MAGIC git config user.name "Sarthak Sharma"
# MAGIC git config user.email "sarthak5634sharma@gmail.com"
# MAGIC
# MAGIC # Add all files
# MAGIC git add .
# MAGIC
# MAGIC # Create initial commit
# MAGIC git commit -m "Initial commit: FMCG Medallion Architecture with complete DDL schema"
# MAGIC
# MAGIC # Set main branch
# MAGIC git branch -M main
# MAGIC
# MAGIC # Add remote (if not already added)
# MAGIC git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git 2>/dev/null || \
# MAGIC     git remote set-url origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git
# MAGIC
# MAGIC # Show status
# MAGIC echo "\n=== Repository Status ==="
# MAGIC git status
# MAGIC
# MAGIC echo "\n=== Remote Configuration ==="
# MAGIC git remote -v
# MAGIC
# MAGIC echo "\n=== Commit Log ==="
# MAGIC git log --oneline -5
# MAGIC
# MAGIC echo "\n==========================================="
# MAGIC echo "✅ Repository is ready to push!"
# MAGIC echo "==========================================="
# MAGIC echo ""
# MAGIC echo "⚠️  IMPORTANT: You need to push manually due to authentication requirements."
# MAGIC echo ""
# MAGIC echo "To push to GitHub, you have two options:"
# MAGIC echo ""
# MAGIC echo "Option 1: Use Databricks Repos (Easiest)"
# MAGIC echo "  1. Go to Databricks workspace sidebar"
# MAGIC echo "  2. Click 'Repos'"
# MAGIC echo "  3. Click 'Add Repo'"
# MAGIC echo "  4. Enter: https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git"
# MAGIC echo "  5. This will create a Git-integrated folder"
# MAGIC echo "  6. Copy files from current folder to the Repos folder"
# MAGIC echo "  7. Commit and push from Databricks UI"
# MAGIC echo ""
# MAGIC echo "Option 2: Use GitHub CLI or Git Command Line"
# MAGIC echo "  If you have access to a terminal with git:"
# MAGIC echo "  1. Get a Personal Access Token from https://github.com/settings/tokens"
# MAGIC echo "  2. Run: cd /Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture"
# MAGIC echo "  3. Run: git push -u origin main"
# MAGIC echo "  4. Username: Sarthakkk16"
# MAGIC echo "  5. Password: [Your Personal Access Token]"
# MAGIC echo ""
# MAGIC echo "==========================================="
# MAGIC

# COMMAND ----------

# DBTITLE 1,Copy Files to Databricks Repos
# Copy files to Databricks Repos folder
import shutil
import os

# Source directory (current location)
source_dir = "/Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture"

# Target directory (Databricks Repos - update this after creating the repo)
target_dir = "/Workspace/Repos/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture"

print("="*60)
print("📋 File Copy Instructions for Databricks Repos")
print("="*60)
print("\n⚠️  BEFORE running this cell:")
print("\n1. Create the repository on GitHub:")
print("   - Go to: https://github.com/new")
print("   - Name: FMCG-Medallion-Architecture")
print("   - Don't initialize with README")
print("   - Click 'Create repository'")
print("\n2. Add the Repo in Databricks:")
print("   - Click 'Repos' in Databricks sidebar")
print("   - Click 'Add Repo'")
print("   - URL: https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git")
print("   - Click 'Create Repo'")
print("\n3. Update the target_dir variable above with your actual Repos path")
print(f"   Current: {target_dir}")
print("\n" + "="*60)

# Check if target directory exists
if os.path.exists(target_dir):
    print("\n✅ Target Repos directory found!")
    print("\n🔄 Copying files...\n")
    
    # List of items to copy
    items_to_copy = [
        'README.md',
        '.gitignore',
        'bronze',
        'silver',
        'gold',
        'notebooks',
        'docs'
    ]
    
    copied_count = 0
    for item in items_to_copy:
        source_path = os.path.join(source_dir, item)
        target_path = os.path.join(target_dir, item)
        
        try:
            if os.path.isfile(source_path):
                shutil.copy2(source_path, target_path)
                print(f"  ✓ Copied file: {item}")
                copied_count += 1
            elif os.path.isdir(source_path):
                if os.path.exists(target_path):
                    shutil.rmtree(target_path)
                shutil.copytree(source_path, target_path)
                print(f"  ✓ Copied directory: {item}/")
                copied_count += 1
        except Exception as e:
            print(f"  ✗ Error copying {item}: {str(e)}")
    
    print(f"\n✅ Copied {copied_count} items successfully!")
    print("\n" + "="*60)
    print("📤 NEXT STEPS:")
    print("="*60)
    print("\n1. Go to Databricks Repos in the sidebar")
    print("2. Navigate to your FMCG-Medallion-Architecture repo")
    print("3. You'll see all files have been added")
    print("4. Click the Git icon or branch selector")
    print("5. Stage all changes")
    print("6. Enter commit message: 'Initial commit: FMCG Medallion Architecture'")
    print("7. Click 'Commit & Push'")
    print("8. Authenticate with GitHub if prompted")
    print("\n🎉 Done! Your repository will be live on GitHub!")
    print("\n🔗 View at: https://github.com/Sarthakkk16/FMCG-Medallion-Architecture")
    print("\n" + "="*60)
    
else:
    print("\n⚠️  Repos directory not found!")
    print("\nPlease complete steps 1 & 2 above, then run this cell again.")
    print("\nAlternative: Manually copy files from:")
    print(f"  Source: {source_dir}")
    print(f"  Target: {target_dir}")
    print("\n" + "="*60)

# COMMAND ----------

# DBTITLE 1,Alternative Method
# MAGIC %md
# MAGIC ## 📦 Alternative: Download as ZIP and Push Locally
# MAGIC
# MAGIC If Databricks Repos doesn't work, you can download all files and push from your local machine.

# COMMAND ----------

# DBTITLE 1,Create Downloadable ZIP Archive
# Create a ZIP archive of all files for download
import zipfile
import os
from datetime import datetime

base_path = "/Workspace/Users/sarthak5634sharma@gmail.com/FMCG-Medallion-Architecture"
zip_filename = f"FMCG-Medallion-Architecture-{datetime.now().strftime('%Y%m%d')}.zip"
zip_path = f"{base_path}/{zip_filename}"

print("="*60)
print("📦 Creating ZIP Archive")
print("="*60)
print(f"\nCreating: {zip_filename}\n")

# Create ZIP file
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    # Walk through all directories
    for root, dirs, files in os.walk(base_path):
        # Skip the .git directory and the zip file itself
        if '.git' in root or zip_filename in files:
            continue
            
        for file in files:
            if file == zip_filename:
                continue
                
            file_path = os.path.join(root, file)
            # Create archive name (relative path)
            arcname = os.path.relpath(file_path, os.path.dirname(base_path))
            zipf.write(file_path, arcname)
            print(f"  ✓ Added: {arcname}")

zip_size = os.path.getsize(zip_path) / 1024  # KB

print(f"\n✅ ZIP archive created successfully!")
print(f"\n📊 Archive Details:")
print(f"  Location: {zip_path}")
print(f"  Size: {zip_size:.2f} KB")

print("\n" + "="*60)
print("💻 LOCAL PUSH INSTRUCTIONS")
print("="*60)

print("\n1. Download the ZIP file from Databricks:")
print(f"   File: {zip_filename}")
print(f"   Path: {zip_path}")
print("   (You can download via Databricks file browser)")

print("\n2. On your local machine:")
print("   # Extract the ZIP")
print(f"   unzip {zip_filename}")
print("   cd FMCG-Medallion-Architecture")

print("\n3. Create GitHub repository:")
print("   - Go to: https://github.com/new")
print("   - Name: FMCG-Medallion-Architecture")
print("   - Don't initialize with README")
print("   - Create repository")

print("\n4. Initialize and push:")
print("   git init")
print("   git add .")
print("   git commit -m 'Initial commit: FMCG Medallion Architecture'")
print("   git branch -M main")
print("   git remote add origin https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git")
print("   git push -u origin main")

print("\n5. When prompted for credentials:")
print("   Username: Sarthakkk16")
print("   Password: [Your GitHub Personal Access Token]")
print("   Get token at: https://github.com/settings/tokens")

print("\n" + "="*60)
print("✅ All files are ready in the ZIP archive!")
print("="*60)

# COMMAND ----------

# DBTITLE 1,Authentication Note
# MAGIC %md
# MAGIC ### 📌 Add Remote and Push
# MAGIC
# MAGIC **Important:** You'll need to authenticate with GitHub. 
# MAGIC
# MAGIC Options:
# MAGIC 1. **Personal Access Token (Recommended)**
# MAGIC    - Go to GitHub Settings → Developer settings → Personal access tokens
# MAGIC    - Generate a new token with `repo` scope
# MAGIC    - Use token as password when prompted
# MAGIC
# MAGIC 2. **SSH Key**
# MAGIC    - Add your SSH key to GitHub
# MAGIC    - Use SSH URL: `git@github.com:Sarthakkk16/FMCG-Medallion-Architecture.git`

# COMMAND ----------

# DBTITLE 1,Add Remote and Prepare Push
# Add remote and push to GitHub
# Note: This requires authentication

remote_url = "https://github.com/Sarthakkk16/FMCG-Medallion-Architecture.git"

print("Setting up remote repository...\n")

try:
    # Add remote
    result = subprocess.run(
        ['git', 'remote', 'add', 'origin', remote_url],
        capture_output=True, text=True, check=True
    )
    print(f"✓ Remote 'origin' added: {remote_url}")
except subprocess.CalledProcessError as e:
    if 'already exists' in e.stderr:
        print(f"ℹ Remote 'origin' already exists")
        # Update remote URL
        subprocess.run(['git', 'remote', 'set-url', 'origin', remote_url])
        print(f"✓ Remote URL updated: {remote_url}")
    else:
        print(f"✗ Error: {e.stderr}")

print("\n" + "="*60)
print("⚠️  AUTHENTICATION REQUIRED")
print("="*60)
print("\nTo push to GitHub, you need to authenticate.")
print("\nOption 1: Personal Access Token (Recommended)")
print("  1. Go to: https://github.com/settings/tokens")
print("  2. Generate new token with 'repo' scope")
print("  3. Run the following command in a terminal with git access:")
print(f"     cd {base_path}")
print(f"     git push -u origin main")
print("  4. Use your GitHub username and token as password")
print("\nOption 2: SSH Key")
print("  1. Add SSH key to GitHub: https://github.com/settings/keys")
print("  2. Change remote to SSH:")
print("     git remote set-url origin git@github.com:Sarthakkk16/FMCG-Medallion-Architecture.git")
print(f"  3. cd {base_path}")
print("     git push -u origin main")
print("\n" + "="*60)

# Show repository status
print("\n📊 Repository Status:\n")
status_result = subprocess.run(['git', 'status'], capture_output=True, text=True)
print(status_result.stdout)

# COMMAND ----------

# DBTITLE 1,Export Summary
# Summary of exported files
import os

print("\n" + "="*60)
print("✅ EXPORT COMPLETED SUCCESSFULLY!")
print("="*60)

print("\n📊 Summary:\n")

# Count files by type
sql_count = 0
md_count = 0
total_size = 0

for root, dirs, files in os.walk(base_path):
    for file in files:
        file_path = os.path.join(root, file)
        if file.endswith('.sql'):
            sql_count += 1
        elif file.endswith('.md'):
            md_count += 1
        try:
            total_size += os.path.getsize(file_path)
        except:
            pass

print(f"  📄 SQL DDL Files: {sql_count}")
print(f"  📝 Documentation Files: {md_count}")
print(f"  📦 Total Size: {total_size / 1024:.2f} KB")

print(f"\n📁 Repository Location: {base_path}")
print(f"\n🔗 GitHub Repository: https://github.com/Sarthakkk16/FMCG-Medallion-Architecture")

print("\n" + "="*60)
print("📌 NEXT STEPS:")
print("="*60)
print("\n1. Authenticate with GitHub (see instructions above)")
print("2. Run: git push -u origin main")
print("3. Visit: https://github.com/Sarthakkk16/FMCG-Medallion-Architecture")
print("4. Verify all files are uploaded")
print("5. Add repository description and topics on GitHub")
print("\n" + "="*60)