-- ================================================
-- Table: fmcg.silver.products
-- Layer: SILVER
-- Description: DDL for products table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.silver.products (
  product_code STRING COLLATE UTF8_BINARY,
  division STRING COLLATE UTF8_BINARY,
  category STRING COLLATE UTF8_BINARY,
  product STRING COLLATE UTF8_BINARY,
  variant STRING COLLATE UTF8_BINARY,
  product_id STRING COLLATE UTF8_BINARY,
  read_timestamp TIMESTAMP,
  file_name STRING COLLATE UTF8_BINARY,
  file_size BIGINT)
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

