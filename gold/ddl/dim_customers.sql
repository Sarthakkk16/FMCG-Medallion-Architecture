-- ================================================
-- Table: fmcg.gold.dim_customers
-- Layer: GOLD
-- Description: DDL for dim_customers table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.dim_customers (
  customer_code STRING COLLATE UTF8_BINARY,
  customer STRING COLLATE UTF8_BINARY,
  market STRING COLLATE UTF8_BINARY,
  platform STRING COLLATE UTF8_BINARY,
  channel STRING COLLATE UTF8_BINARY)
USING delta
COMMENT 'Created by the file upload UI'
DEFAULT COLLATION UTF8_BINARY
TBLPROPERTIES (
  'delta.checkpoint.writeStatsAsJson' = 'false',
  'delta.checkpoint.writeStatsAsStruct' = 'true',
  'delta.enableDeletionVectors' = 'true',
  'delta.feature.appendOnly' = 'supported',
  'delta.feature.deletionVectors' = 'supported',
  'delta.feature.invariants' = 'supported',
  'delta.minReaderVersion' = '3',
  'delta.minWriterVersion' = '7',
  'delta.parquet.compression.codec' = 'zstd')

