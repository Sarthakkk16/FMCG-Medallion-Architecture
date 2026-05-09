# FMCG Medallion Architecture - Technical Documentation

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
df_validated = df_bronze     .filter(col('customer_id').isNotNull())     .filter(col('order_date') <= current_date())     .filter(col('quantity') > 0)     .dropDuplicates(['order_id'])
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
