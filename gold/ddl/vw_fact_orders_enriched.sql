-- ================================================
-- Table: fmcg.gold.vw_fact_orders_enriched
-- Layer: GOLD
-- Description: DDL for vw_fact_orders_enriched table
-- Generated: 2026-05-09
-- ================================================

CREATE VIEW gold.vw_fact_orders_enriched (
  date,
  product_code,
  customer_code,
  date_key,
  year,
  month_name,
  month_short_name,
  quarter,
  year_quarter,
  customer,
  market,
  platform,
  channel,
  division,
  category,
  product,
  variant,
  sold_quantity,
  price_inr,
  total_amount_inr)
DEFAULT COLLATION UTF8_BINARY
WITH SCHEMA COMPENSATION
AS (
    SELECT 
        fo.date,
        fo.product_code,
        fo.customer_code,

        -- Date attributes
        dd.date_key,
        dd.year,
        dd.month_name,
        dd.month_short_name,
        dd.quarter,
        dd.year_quarter,

        -- Customer attributes
        dc.customer,
        dc.market,
        dc.platform,
        dc.channel,

        -- Product attributes
        dp.division,
        dp.category,
        dp.product,
        dp.variant,

        -- Metrics
        fo.sold_quantity,
        gp.price_inr,

        -- Derived Metric: Amount
        (fo.sold_quantity * gp.price_inr) AS total_amount_inr
    
    FROM fmcg.gold.fact_orders fo

    -- Join with Date Dimension
    LEFT JOIN fmcg.gold.dim_date dd
           ON fo.date = dd.month_start_date

    -- Join with Customers
    LEFT JOIN fmcg.gold.dim_customers dc 
           ON fo.customer_code = dc.customer_code

    -- Join with Products
    LEFT JOIN fmcg.gold.dim_products dp 
           ON fo.product_code = dp.product_code

    -- Join with Price (year-based)
    LEFT JOIN fmcg.gold.dim_gross_price gp 
           ON fo.product_code = gp.product_code
          AND YEAR(fo.date) = gp.year
)

