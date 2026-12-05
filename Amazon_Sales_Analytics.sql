USE amazon_sales_db;

SHOW DATABASES;

USE amazon_sales_db;

SELECT COUNT(*) FROM sales;

SELECT * FROM sales LIMIT 10;

DESCRIBE sales;

SELECT COUNT(*) AS Total_Rows
FROM sales;


##Calculating the Total Revenue
##Q. How much revenue did the business generate??
USE amazon_sales_db;

SELECT
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Total_Revenue
FROM sales;


##Calculating the Total unique order
##Q. How many unique order were placed??
SELECT
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales;


##Calculating the Total unique customer
##Q. How many customers purchased products?
SELECT
    COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM sales;


##Category wise revenue
##Q. Which product categry gernates a highest revenue?
SELECT
    Category,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Total_Revenue
FROM sales
GROUP BY Category
ORDER BY Total_Revenue DESC;


##Top 10 product by revenue
##Q. Which 10 products generate the highest revenue?
SELECT
    Product,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Total_Revenue
FROM sales
GROUP BY Product
ORDER BY Total_Revenue DESC
LIMIT 10;


##The region-wise revenue
##Q. Which region generates the highest revenue?
SELECT
    Region,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Total_Revenue
FROM sales
GROUP BY Region
ORDER BY Total_Revenue DESC;


##Payment method analysis
##Q. Which pament methid is most commomly used by customers??
SELECT
    Payment_Method,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Payment_Method
ORDER BY Total_Orders DESC;


##Monthly Revenue analysis
##Q. How does the revenue changes month by month?
SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Monthly_Revenue
FROM sales
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Sales_Month;

##Order status distribution
##Q. How many orders were delivered, cancelled, returned and pending?
WITH order_status AS (
    SELECT
        Order_ID,
        MAX(Order_Status) AS Status
    FROM sales
    GROUP BY Order_ID
)
SELECT
    Status,
    COUNT(*) AS Total_Orders
FROM order_status
GROUP BY Status
ORDER BY Total_Orders DESC;


##Average order value 
##Q. What is the average revenue generated per delivered order?
SELECT
    ROUND(
        SUM(Recognized_Revenue_INR) /
        COUNT(DISTINCT CASE
            WHEN Order_Status = 'Delivered' THEN Order_ID
        END),
        2
    ) AS Average_Order_Value
FROM sales;


##Top 10 customers by revenue
##Q. Which customer generate the highest revenue?
SELECT
    Customer_ID,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Total_Revenue
FROM sales
GROUP BY Customer_ID
ORDER BY Total_Revenue DESC
LIMIT 10;


##Order cancelation rate 
##Q. What percentage the orders were cancelled?
WITH order_status AS (
    SELECT
        Order_ID,
        MAX(Order_Status) AS Status
    FROM sales
    GROUP BY Order_ID
)
SELECT
    COUNT(*) AS Total_Orders,
    SUM(CASE WHEN Status = 'Cancelled' THEN 1 ELSE 0 END)
        AS Cancelled_Orders,
    ROUND(
        100.0 * SUM(CASE WHEN Status = 'Cancelled' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS Cancellation_Rate_Percent
FROM order_status;


##Order return rate
##Q. What percentage of order were returned?
WITH order_status AS (
    SELECT
        Order_ID,
        MAX(Order_Status) AS Status
    FROM sales
    GROUP BY Order_ID
)
SELECT
    COUNT(*) AS Total_Orders,
    SUM(CASE WHEN Status = 'Returned' THEN 1 ELSE 0 END)
        AS Returned_Orders,
    ROUND(
        100.0 * SUM(CASE WHEN Status = 'Returned' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS Return_Rate_Percent
FROM order_status;


##Year-wise revenue analysis
##Q. How much revenue was gernated in each year?
SELECT
    YEAR(Order_Date) AS Sales_Year,
    ROUND(SUM(Recognized_Revenue_INR), 2) AS Annual_Revenue
FROM sales
GROUP BY YEAR(Order_Date)
ORDER BY Sales_Year;


##Category-wise units sold
##Q. Which product category sells the highest number of units?
SELECT
    Category,
    SUM(Quantity) AS Total_Units_Sold
FROM sales
WHERE Order_Status = 'Delivered'
GROUP BY Category
ORDER BY Total_Units_Sold DESC;


