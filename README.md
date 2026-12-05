# Amazon-Style Sales Analytics Dashboard

An end-to-end Sales Analytics project built using **Python, MySQL, SQL, Power BI and DAX** to analyze sales performance, customer activity, product revenue and regional trends.

> **Note:** This project uses simulated Amazon-style sales data for educational and portfolio purposes. It is not actual Amazon business data.

## Project Overview

The objective of this project is to transform raw sales data into meaningful business insights through data cleaning, database management, SQL analysis and interactive dashboard visualization.

The project covers the complete data analytics workflow, from data preprocessing to interactive reporting.

## Technologies Used

| Technology           | Purpose |
|----------------------|---------|
| Python               | Data cleaning and preprocessing |
| Pandas & NumPy       | Data manipulation |
| Matplotlib & Seaborn | Data visualization |
| MySQL                | Database storage |
| SQL                  | Sales data analysis |
| Power BI             | Interactive dashboard |
| DAX                  | Measures and KPI calculations |
| Excel / CSV          | Dataset storage and handling |

## Dataset Information

The project uses a simulated sales dataset covering 2024–2026.

- Total records: 24,959
- Unique orders: 12,500
- Unique customers: 5,570
- Product categories: 8
- Products: 30
- Indian cities: 20

### Important Dataset Columns

- Order_ID
- Order_Date
- Customer_ID
- Product
- Category
- Quantity
- Unit_Price_INR
- Recognized_Revenue_INR
- Order_Status
- Payment_Method
- City
- State
- Region
- Sales_Channel

## Project Workflow

### 1. Data Cleaning Using Python

- Loaded the raw Excel dataset using Pandas.
- Checked and handled missing values.
- Identified duplicate records.
- Validated quantities, prices and discount calculations.
- Checked data consistency.
- Exported the cleaned dataset into CSV format.

### 2. Database Management Using MySQL

- Created the `amazon_sales_db` database.
- Imported the cleaned dataset into MySQL.
- Created the `sales` table.
- Verified the imported records.
- Used SQL to analyze sales performance.

### 3. SQL Analysis

Completed 15 SQL queries covering:

- Total revenue and orders
- Category-wise revenue
- Top-performing products
- Region-wise sales
- City-wise sales
- Customer analysis
- Payment method analysis
- Monthly and yearly sales trends
- Order status analysis

### 4. Power BI Dashboard

Created an interactive dashboard containing:

**KPI Cards**
- Total Revenue
- Total Orders
- Total Customers
- Units Sold

**Visualizations**
- Revenue by Product Category
- Yearly Revenue Trend
- Top 8 Products by Revenue
- Sales by Payment Method
- Revenue by Region
- City-wise Sales Performance Across India (Map)

**Interactive Filters**
- Year
- Category
- Region

### 5. DAX Measures

Used DAX to calculate important business metrics, including:

- Total Revenue
- Total Orders
- Total Customers
- Units Sold

## Key Business Metrics

|      Metric       |     Result |
|-------------------|-----------:|
| Total Revenue     | ₹4,69,20,472.80 |
| Total Orders      | 12,500 |
| Total Customers   | 5,570 |
| Units Sold        | 33,121 |

*Revenue represents recognized revenue from delivered order lines. The dataset contains partial-year data for 2026 through November.*

## Dashboard Preview

![Amazon-Style Sales Analytics Dashboard](Amazon_Sales_Analytics_Dashboard.png.png)

## Project Files

- `data_analysis.py` – Python data cleaning and analysis.
- `import_to_mysql.py` – Imports cleaned data into MySQL.
- `amazon_sales_analysis.sql` – SQL analysis queries.
- `Amazon_Sales_Analytics_Dashboard.png` – Dashboard screenshot.
- `powerbi/Amazon_Sales_Analytics_Dashboard.pdf` – Dashboard PDF report.
- `powerbi/Amazon_Sales_Analytics_Dashboard.pbix` – Editable Power BI dashboard.
- `visualizations/` – Python-generated charts.
- `data/` – Dataset files.

## Key Learnings

- Data cleaning and preprocessing using Python.
- Database creation and data importing using MySQL.
- Writing SQL queries for business analysis.
- Creating interactive dashboards in Power BI.
- Building calculated measures using DAX.
- Transforming raw data into meaningful business insights.

## Future Improvements

- Add advanced customer segmentation.
- Implement sales forecasting using Machine Learning.
- Develop automated reporting.
- Add more advanced business performance metrics.

## Author

**Shivam Vashisth**

B.Tech Computer Science (Data Science)

Interested in Data Analytics, Data Science and Business Intelligence.

[LinkedIn](https://www.linkedin.com/in/shivam-vashisth-254936334/)

[GitHub](https://github.com/shivamvashisth-ds)

---

⭐ If you find this project interesting, feel free to explore the repository.
