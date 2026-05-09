-- ================================================
-- Table: fmcg.silver.gross_price
-- Layer: SILVER
-- Description: DDL for gross_price table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.silver.gross_price (
  product_id INT,
  product_code STRING COLLATE UTF8_BINARY,
  month DATE,
  gross_price DOUBLE,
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

