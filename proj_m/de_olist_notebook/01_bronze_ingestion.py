# Databricks notebook source
import os

volume_path = "/Volumes/workspace/olist_project/raw_data/olist Customer/"
catalog_schema = "workspace.olist_project"

# List all CSV files in the volume
files = dbutils.fs.ls(volume_path)
csv_files = [f for f in files if f.name.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files to ingest.")

for f in csv_files:
    # Clean table name: e.g., olist_orders_dataset.csv -> bronze_orders
    table_suffix = (
        f.name.replace("olist_", "")
        .replace("_dataset.csv", "")
        .replace(".csv", "")
        .replace("-", "_")
        .lower()
    )
    bronze_table = f"{catalog_schema}.bronze_{table_suffix}"

    # Read raw CSV as strings to prevent schema failures during ingestion
    df_raw = (
        spark.read.option("header", "true")
        .option("inferSchema", "false")
        .csv(f.path)
    )

    # Save as Delta table
    df_raw.write.format("delta").mode("overwrite").saveAsTable(bronze_table)
    print(f"Loaded {bronze_table} -> {df_raw.count()} rows")