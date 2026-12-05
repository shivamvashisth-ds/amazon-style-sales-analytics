
import pandas as pd
import numpy as np

# Load Amazon sales dataset
df = pd.read_excel("data/amazon_style_sales_2024_2026_simulated.xlsx")

# Display first 5 rows
print("\n===== FIRST 5 ROWS =====")
print(df.head())

# Dataset dimensions
print("\n===== DATASET SHAPE =====")
print(df.shape)

# Dataset information
print("\n===== DATASET INFORMATION =====")
df.info()

# Check missing values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

###### Checking Duplicate records

# 1. Check duplicate rows

print("\n===== DUPLICATE RECORDS =====")

duplicates = df.duplicated().sum()

print("Total duplicate rows:", duplicates)

# 2. Check duplicate Order IDs

print("\n===== UNIQUE ORDERS =====")

print("Total unique orders:", df["Order_ID"].nunique())

# 3. Check order status

print("\n===== ORDER STATUS =====")

print(df["Order_Status"].value_counts())

# 4. Check negative or zero quantities

print("\n===== INVALID QUANTITIES =====")

print("Quantity <= 0:", (df["Quantity"] <= 0).sum())

# 5. Check invalid prices

print("\n===== INVALID PRICES =====")

print("Unit price <= 0:", (df["Unit_Price_INR"] <= 0).sum())

# 6. Check discount percentage

print("\n===== DISCOUNT VALIDATION =====")

print("Invalid discounts:",
      ((df["Discount_Pct"] < 0) |
       (df["Discount_Pct"] > 1)).sum())


### Now Verifying Sales Calculation


# SALES CALCULATION VALIDATION

expected_gross = (
    df["Quantity"] * df["Unit_Price_INR"]
)

gross_errors = (
    (df["Gross_Sales_INR"] - expected_gross).abs() > 0.02
).sum()

expected_discount = (
    df["Gross_Sales_INR"] * df["Discount_Pct"]
)

discount_errors = (
    (df["Discount_Amount_INR"] - expected_discount).abs() > 0.02
).sum()

expected_order_value = (
    df["Gross_Sales_INR"] - df["Discount_Amount_INR"]
)

order_value_errors = (
    (df["Order_Value_INR"] - expected_order_value).abs() > 0.02
).sum()

print("\n===== SALES CALCULATION VALIDATION =====")

print("Gross Sales Errors:", gross_errors)
print("Discount Errors:", discount_errors)
print("Order Value Errors:", order_value_errors)


### Data Cleaning and Export 


# =============================
# FINAL DATA CLEANING
# =============================

print("\n===== FINAL DATA CLEANING =====")

# Create a copy of original dataset
df_clean = df.copy()

# Remove duplicate rows
df_clean = df_clean.drop_duplicates()

# Remove extra spaces from text columns
text_columns = df_clean.select_dtypes(
    include=["object"]
).columns

for col in text_columns:
    df_clean[col] = df_clean[col].str.strip()

# Convert Order_Date to datetime
df_clean["Order_Date"] = pd.to_datetime(
    df_clean["Order_Date"],
    errors="coerce"
)

# Remove rows with invalid dates
df_clean = df_clean.dropna(subset=["Order_Date"])

# Check final missing values
print("\nMissing values after cleaning:")
print(df_clean.isnull().sum())

# Final dataset information
print("\nFinal dataset shape:")
print(df_clean.shape)

# Export cleaned dataset
df_clean.to_csv(
    "data/amazon_sales_cleaned.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")


### Exploratory Data Analysis (EDA)


# =====================================
# EXPLORATORY DATA ANALYSIS
# =====================================

print("\n===== SALES OVERVIEW =====")

total_revenue = df_clean["Recognized_Revenue_INR"].sum()

total_orders = df_clean["Order_ID"].nunique()

total_customers = df_clean["Customer_ID"].nunique()

total_quantity = df_clean.loc[
    df_clean["Order_Status"] == "Delivered",
    "Quantity"
].sum()

print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Units Sold:", total_quantity)


# CATEGORY-WISE REVENUE

print("\n===== CATEGORY-WISE REVENUE =====")

category_sales = (
    df_clean.groupby("Category")["Recognized_Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
)

print(category_sales)


# TOP 10 PRODUCTS

print("\n===== TOP 10 PRODUCTS =====")

top_products = (
    df_clean.groupby("Product")["Recognized_Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)


# REGION-WISE REVENUE

print("\n===== REGION-WISE REVENUE =====")

region_sales = (
    df_clean.groupby("Region")["Recognized_Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
)

print(region_sales)


# PAYMENT METHOD ANALYSIS

print("\n===== PAYMENT METHOD ANALYSIS =====")

payment_analysis = (
    df_clean.groupby("Payment_Method")["Order_ID"]
    .nunique()
    .sort_values(ascending=False)
)

print(payment_analysis)


# MONTHLY SALES TREND

print("\n===== MONTHLY SALES TREND =====")

df_clean["Year_Month"] = (
    df_clean["Order_Date"].dt.to_period("M")
)

monthly_sales = (
    df_clean.groupby("Year_Month")["Recognized_Revenue_INR"]
    .sum()
)

print(monthly_sales)


### Creating Python Visualization


import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for charts
os.makedirs("visualizations", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Category-wise Revenue
plt.figure(figsize=(10, 6))

category_sales.sort_values().plot(
    kind="barh",
    color="steelblue"
)

plt.title("Revenue by Product Category")
plt.xlabel("Revenue (INR)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("visualizations/category_revenue.png")
plt.close()


# 2. Top 10 Products
plt.figure(figsize=(11, 6))

top_products.sort_values().plot(
    kind="barh",
    color="orange"
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (INR)")
plt.tight_layout()
plt.savefig("visualizations/top_products.png")
plt.close()


# 3. Region-wise Revenue
plt.figure(figsize=(8, 5))

region_sales.plot(
    kind="bar",
    color="seagreen"
)

plt.title("Revenue by Region")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/region_revenue.png")
plt.close()


# 4. Monthly Revenue Trend
plt.figure(figsize=(13, 6))

monthly_sales.index = monthly_sales.index.astype(str)

monthly_sales.plot(
    kind="line",
    marker="o",
    color="purple"
)

plt.title("Monthly Revenue Trend (2024-2026)")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("visualizations/monthly_revenue.png")
plt.close()

print("\nAll visualizations saved successfully!")

