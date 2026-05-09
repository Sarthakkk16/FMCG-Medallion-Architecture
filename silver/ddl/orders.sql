-- ================================================
-- Table: fmcg.silver.orders
-- Layer: SILVER
-- Description: DDL for orders table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.silver.orders (
  order_id STRING COLLATE UTF8_BINARY,
  order_placement_date DATE,
  customer_id STRING COLLATE UTF8_BINARY,
  product_id INT,
  order_qty DOUBLE,
  read_timestamp TIMESTAMP,
  file_name STRING COLLATE UTF8_BINARY,
  file_size BIGINT,
  prodcut_id STRING COLLATE UTF8_BINARY,
  product_code STRING COLLATE UTF8_BINARY)
USING delta
DEFAULT COLLATION UTF8_BINARY
TBLPROPERTIES (
  'delta.enableChangeDataFeed' = 'true',
  'delta.enableDeletionVectors' = 'true',
  'delta.feature.appendOnly' = 'supported',
  'delta.feature.changeDataFeed' = 'supported',
  'delta.feature.deletionVectors' = 'supported',
  'delta.feature.invariants' = 'supported',
  'delta.minReaderVersion' = '3',
  'delta.minWriterVersion' = '7',
  'delta.parquet.compression.codec' = 'zstd')

