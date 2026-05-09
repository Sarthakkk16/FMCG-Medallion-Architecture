-- ================================================
-- Table: fmcg.gold.sb_dim_products
-- Layer: GOLD
-- Description: DDL for sb_dim_products table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.sb_dim_products (
  product_code STRING COLLATE UTF8_BINARY,
  product_id STRING COLLATE UTF8_BINARY,
  division STRING COLLATE UTF8_BINARY,
  category STRING COLLATE UTF8_BINARY,
  product STRING COLLATE UTF8_BINARY,
  variant STRING COLLATE UTF8_BINARY)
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

