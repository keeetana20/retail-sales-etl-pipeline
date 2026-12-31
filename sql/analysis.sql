##Query 1: Total revenue and profit
SELECT
    SUM(total_sales) AS total_revenue,
    SUM(total_cost) AS total_cost,
    SUM(profit) AS total_profit
FROM sales;


##Query 2: Best-selling products
SELECT
    product,
    SUM(quantity) AS units_sold,
    SUM(total_sales) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC;

##Query 3: Regional sales analysis

SELECT
    region,
    SUM(total_sales) AS revenue,
    SUM(profit) AS profit
FROM sales
GROUP BY region
ORDER BY revenue DESC;


##Query 4: Monthly sales analysis

SELECT
    MONTH(order_date) AS month,
    SUM(total_sales) AS revenue
FROM sales
GROUP BY MONTH(order_date)
ORDER BY month;

##Query 5: Top customers
SELECT
    customer_id,
    SUM(total_sales) AS total_spending
FROM sales
GROUP BY customer_id
ORDER BY total_spending DESC
LIMIT 5;