-- ================================================
-- Table: fmcg.gold.dim_products
-- Layer: GOLD
-- Description: DDL for dim_products table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.dim_products (
  product_code STRING COLLATE UTF8_BINARY,
  division STRING COLLATE UTF8_BINARY,
  category STRING COLLATE UTF8_BINARY,
  product STRING COLLATE UTF8_BINARY,
  variant STRING COLLATE UTF8_BINARY)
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

