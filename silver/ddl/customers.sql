-- ================================================
-- Table: fmcg.silver.customers
-- Layer: SILVER
-- Description: DDL for customers table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.silver.customers (
  customer_id STRING COLLATE UTF8_BINARY,
  customer_name STRING COLLATE UTF8_BINARY,
  city STRING COLLATE UTF8_BINARY,
  read_timestamp TIMESTAMP,
  file_name STRING COLLATE UTF8_BINARY,
  file_size BIGINT,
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

