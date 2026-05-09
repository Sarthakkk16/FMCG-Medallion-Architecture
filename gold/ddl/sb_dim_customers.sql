-- ================================================
-- Table: fmcg.gold.sb_dim_customers
-- Layer: GOLD
-- Description: DDL for sb_dim_customers table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.sb_dim_customers (
  customer_id STRING COLLATE UTF8_BINARY,
  customer_name STRING COLLATE UTF8_BINARY,
  city STRING COLLATE UTF8_BINARY,
  customer STRING COLLATE UTF8_BINARY,
  market STRING COLLATE UTF8_BINARY,
  platform STRING COLLATE UTF8_BINARY,
  channel STRING COLLATE UTF8_BINARY)
USING delta
DEFAULT COLLATION UTF8_BINARY
TBLPROPERTIES (
  'delta.enableChangeDataFeed' = 'True',
  'delta.enableDeletionVectors' = 'true',
  'delta.feature.appendOnly' = 'supported',
  'delta.feature.changeDataFeed' = 'supported',
  'delta.feature.deletionVectors' = 'supported',
  'delta.feature.invariants' = 'supported',
  'delta.minReaderVersion' = '3',
  'delta.minWriterVersion' = '7',
  'delta.parquet.compression.codec' = 'zstd')

