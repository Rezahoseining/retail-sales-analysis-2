# 01_retail_sales_eda_advanced.py
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------
# 1️⃣ Load Data
# ---------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "..", "data", "raw_superstore.csv")

try:
    df = pd.read_csv(csv_path)
except UnicodeDecodeError:
    df = pd.read_csv(csv_path, encoding='latin1')

print(f"[INFO] Data Loaded Successfully! Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# ---------------------------------
# 2️⃣ Preprocessing
# ---------------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Quarter"] = df["Order Date"].dt.quarter

# ---------------------------------
# 3️⃣ KPI Summary
# ---------------------------------
total_sales = df["Sales"].sum()
total_orders = df["Order ID"].nunique()
average_order_value = total_sales / total_orders
total_profit = df["Profit"].sum()
profit_margin = total_profit / total_sales

print("===== Overall KPIs =====")
print("Total Sales:", total_sales)
print("Total Orders:", total_orders)
print("Average Order Value (AOV):", average_order_value)
print("Total Profit:", total_profit)
print("Profit Margin:", round(profit_margin*100, 2), "%")

# ---------------------------------
# 4️⃣ Region Analysis
# ---------------------------------
region_kpi = df.groupby("Region").agg({"Sales": "sum", "Profit": "sum"}).reset_index()
print("\n[INFO] Region KPI:")
print(region_kpi)

plt.figure(figsize=(8,5))
sns.barplot(data=region_kpi, x="Region", y="Sales")
plt.title("Total Sales by Region")
plt.ylabel("Sales")
plt.xlabel("Region")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(data=region_kpi, x="Region", y="Profit")
plt.title("Total Profit by Region")
plt.ylabel("Profit")
plt.xlabel("Region")
plt.tight_layout()
plt.show()

# ---------------------------------
# 5️⃣ Sub-Category Analysis
# ---------------------------------
top_subcat = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(5)
print("\n[INFO] Top 5 Sub-Categories by Sales:")
print(top_subcat)

plt.figure(figsize=(10,5))
sns.barplot(x=top_subcat.index, y=top_subcat.values)
plt.title("Top 5 Sub-Categories by Sales")
plt.ylabel("Sales")
plt.xlabel("Sub-Category")
plt.tight_layout()
plt.show()

# ---------------------------------
# 6️⃣ Product Analysis (Top 5)
# ---------------------------------
top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(5)
print("\n[INFO] Top 5 Products by Sales:")
print(top_products)

plt.figure(figsize=(12,5))
sns.barplot(x=top_products.index, y=top_products.values)
plt.title("Top 5 Products by Sales")
plt.ylabel("Sales")
plt.xlabel("Product Name")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# ---------------------------------
# 7️⃣ Monthly Sales Trend
# ---------------------------------
monthly_sales = df.groupby(["Year","Month"])["Sales"].sum()
monthly_sales.index = pd.to_datetime([f"{y}-{m}-01" for y, m in monthly_sales.index])
monthly_sales.plot(kind="line", figsize=(12,5))
plt.title("Monthly Sales Trend")
plt.ylabel("Sales")
plt.xlabel("Month-Year")
plt.tight_layout()
plt.show()

# ---------------------------------
# 8️⃣ Quarterly Sales Trend
# ---------------------------------
quarter_sales = df.groupby(["Year","Quarter"])["Sales"].sum().reset_index()
plt.figure(figsize=(10,5))
sns.barplot(data=quarter_sales, x="Quarter", y="Sales", hue="Year")
plt.title("Quarterly Sales Trend")
plt.ylabel("Sales")
plt.xlabel("Quarter")
plt.tight_layout()
plt.show()

# ---------------------------------
# 9️⃣ Export aggregated KPIs (optional)
# ---------------------------------
output_csv = os.path.join(BASE_DIR, "..", "outputs", "eda_advanced_output.csv")
df.to_csv(output_csv, index=False)
print(f"[INFO] Advanced EDA CSV saved to: {output_csv}")

print("\n[INFO] EDA Advanced Completed! Now extract 3-5 actionable insights from the charts and KPIs.")
