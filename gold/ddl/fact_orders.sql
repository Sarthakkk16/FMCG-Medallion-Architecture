-- ================================================
-- Table: fmcg.gold.fact_orders
-- Layer: GOLD
-- Description: DDL for fact_orders table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.fact_orders (
  date DATE,
  product_code STRING COLLATE UTF8_BINARY,
  customer_code STRING COLLATE UTF8_BINARY,
  sold_quantity BIGINT)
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

