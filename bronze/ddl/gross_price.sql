-- ================================================
-- Table: fmcg.bronze.gross_price
-- Layer: BRONZE
-- Description: DDL for gross_price table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.bronze.gross_price (
  product_id INT,
  month STRING COLLATE UTF8_BINARY,
  gross_price STRING COLLATE UTF8_BINARY,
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

