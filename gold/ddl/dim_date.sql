-- ================================================
-- Table: fmcg.gold.dim_date
-- Layer: GOLD
-- Description: DDL for dim_date table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.dim_date (
  month_start_date DATE,
  date_key INT,
  year INT,
  month_name STRING COLLATE UTF8_BINARY,
  month_short_name STRING COLLATE UTF8_BINARY,
  month INT,
  quarter STRING COLLATE UTF8_BINARY,
  year_quarter STRING COLLATE UTF8_BINARY)
USING delta
DEFAULT COLLATION UTF8_BINARY
TBLPROPERTIES (
  'delta.enableDeletionVectors' = 'true',
  'delta.feature.appendOnly' = 'supported',
  'delta.feature.deletionVectors' = 'supported',
  'delta.feature.invariants' = 'supported',
  'delta.minReaderVersion' = '3',
  'delta.minWriterVersion' = '7',
  'delta.parquet.compression.codec' = 'zstd')

