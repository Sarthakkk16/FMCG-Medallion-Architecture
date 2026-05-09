-- ================================================
-- Table: fmcg.gold.sb_factorders
-- Layer: GOLD
-- Description: DDL for sb_factorders table
-- Generated: 2026-05-09
-- ================================================

CREATE TABLE fmcg.gold.sb_factorders (
  order_id STRING COLLATE UTF8_BINARY,
  date DATE,
  customer_code STRING COLLATE UTF8_BINARY,
  product_code STRING COLLATE UTF8_BINARY,
  product_id INT,
  sold_quantity DOUBLE)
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

