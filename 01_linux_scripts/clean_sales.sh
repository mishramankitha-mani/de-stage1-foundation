#!/bin/bash
# Automated Data Quality & Deduplication Script

RAW_FILE="data/raw_sales_day1.csv"
CLEAN_FILE="data/clean_sales_day1.csv"

echo "--- Starting Data Cleaning Pipeline ---"
echo "Raw row count (including header): $(wc -l < $RAW_FILE)"

# Keep header, filter out FAILED/CORRUPTED rows, and remove exact duplicates
head -n 1 $RAW_FILE > $CLEAN_FILE
tail -n +2 $RAW_FILE | grep -Ev "FAILED|CORRUPTED" | sort -u >> $CLEAN_FILE

echo "Clean row count (including header): $(wc -l < $CLEAN_FILE)"
echo "--- Pipeline Complete! Output saved to $CLEAN_FILE ---"
