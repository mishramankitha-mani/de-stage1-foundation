# Databricks notebook source
from pyspark.sql import functions as F

schema = "workspace.olist_project"

# 1. Clean Orders
df_orders = (
    spark.table(f"{schema}.bronze_orders")
    .dropDuplicates(["order_id"])
    .withColumn("order_purchase_timestamp", F.to_timestamp("order_purchase_timestamp"))
    .withColumn("order_approved_at", F.to_timestamp("order_approved_at"))
    .withColumn("order_delivered_carrier_date", F.to_timestamp("order_delivered_carrier_date"))
    .withColumn("order_delivered_customer_date", F.to_timestamp("order_delivered_customer_date"))
    .withColumn("order_estimated_delivery_date", F.to_timestamp("order_estimated_delivery_date"))
    .withColumn("processed_at", F.current_timestamp())
)
df_orders.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{schema}.silver_orders")

# 2. Clean Customers
df_customers = (
    spark.table(f"{schema}.bronze_customers")
    .dropDuplicates(["customer_id"])
    .withColumn("customer_city", F.initcap(F.trim("customer_city")))
    .withColumn("customer_state", F.upper(F.trim("customer_state")))
    .withColumn("processed_at", F.current_timestamp())
)
df_customers.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{schema}.silver_customers")

# 3. Clean Order Items
df_items = (
    spark.table(f"{schema}.bronze_order_items")
    .dropDuplicates(["order_id", "order_item_id"])
    .withColumn("price", F.col("price").cast("double"))
    .withColumn("freight_value", F.col("freight_value").cast("double"))
    .withColumn("total_item_value", F.round(F.col("price") + F.col("freight_value"), 2))
    .withColumn("shipping_limit_date", F.to_timestamp("shipping_limit_date"))
    .withColumn("processed_at", F.current_timestamp())
)
df_items.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{schema}.silver_order_items")

# 4. Clean Order Payments
df_payments = (
    spark.table(f"{schema}.bronze_order_payments")
    .dropDuplicates(["order_id", "payment_sequential"])
    .withColumn("payment_sequential", F.col("payment_sequential").cast("int"))
    .withColumn("payment_installments", F.col("payment_installments").cast("int"))
    .withColumn("payment_value", F.col("payment_value").cast("double"))
    .withColumn("processed_at", F.current_timestamp())
)
df_payments.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{schema}.silver_order_payments")

# 5. Clean Products (enrich with English category names)
df_products_raw = spark.table(f"{schema}.bronze_products").dropDuplicates(["product_id"])
df_translation = spark.table(f"{schema}.bronze_product_category_name_translation")

df_products = (
    df_products_raw.join(df_translation, on="product_category_name", how="left")
    .withColumn(
        "product_category_english",
        F.coalesce(F.col("product_category_name_english"), F.lit("unknown"))
    )
    .drop("product_category_name_english")
    .withColumn("product_weight_g", F.col("product_weight_g").cast("double"))
    .withColumn("processed_at", F.current_timestamp())
)
df_products.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(f"{schema}.silver_products")

# Verify row counts
for t in ["silver_orders", "silver_customers", "silver_order_items", "silver_order_payments", "silver_products"]:
    print(f"{t} -> {spark.table(f'{schema}.{t}').count()} rows")