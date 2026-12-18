# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.olist_project.gold_monthly_sales AS
# MAGIC SELECT
# MAGIC     DATE_FORMAT(o.order_purchase_timestamp, 'yyyy-MM') AS order_month,
# MAGIC     COUNT(DISTINCT o.order_id) AS total_orders,
# MAGIC     ROUND(SUM(i.price), 2) AS total_product_revenue,
# MAGIC     ROUND(SUM(i.freight_value), 2) AS total_freight_revenue,
# MAGIC     ROUND(SUM(i.total_item_value), 2) AS gross_revenue
# MAGIC FROM workspace.olist_project.silver_orders o
# MAGIC INNER JOIN workspace.olist_project.silver_order_items i
# MAGIC     ON o.order_id = i.order_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC GROUP BY order_month
# MAGIC ORDER BY order_month;
# MAGIC
# MAGIC SELECT * FROM workspace.olist_project.gold_monthly_sales LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.olist_project.gold_sales_by_state AS
# MAGIC SELECT
# MAGIC     c.customer_state,
# MAGIC     COUNT(DISTINCT o.order_id) AS total_orders,
# MAGIC     COUNT(DISTINCT c.customer_unique_id) AS unique_customers,
# MAGIC     ROUND(SUM(i.total_item_value), 2) AS total_revenue,
# MAGIC     ROUND(SUM(i.total_item_value) / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
# MAGIC FROM workspace.olist_project.silver_orders o
# MAGIC INNER JOIN workspace.olist_project.silver_customers c
# MAGIC     ON o.customer_id = c.customer_id
# MAGIC INNER JOIN workspace.olist_project.silver_order_items i
# MAGIC     ON o.order_id = i.order_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC GROUP BY c.customer_state
# MAGIC ORDER BY total_revenue DESC;
# MAGIC
# MAGIC SELECT * FROM workspace.olist_project.gold_sales_by_state LIMIT 10;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.olist_project.gold_top_categories AS
# MAGIC SELECT
# MAGIC     p.product_category_english AS category,
# MAGIC     COUNT(DISTINCT i.order_id) AS total_orders,
# MAGIC     COUNT(*) AS total_items_sold,
# MAGIC     ROUND(SUM(i.price), 2) AS total_product_revenue,
# MAGIC     ROUND(AVG(i.price), 2) AS avg_item_price
# MAGIC FROM workspace.olist_project.silver_order_items i
# MAGIC INNER JOIN workspace.olist_project.silver_orders o
# MAGIC     ON i.order_id = o.order_id
# MAGIC INNER JOIN workspace.olist_project.silver_products p
# MAGIC     ON i.product_id = p.product_id
# MAGIC WHERE o.order_status = 'delivered'
# MAGIC GROUP BY p.product_category_english
# MAGIC ORDER BY total_product_revenue DESC;
# MAGIC
# MAGIC SELECT * FROM workspace.olist_project.gold_top_categories LIMIT 10;