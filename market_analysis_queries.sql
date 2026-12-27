-- Market Analyst Portfolio | SQLite SQL analysis
-- The Python runner imports the cleaned Excel tabs into SQLite before running these queries.
-- All source data is synthetic. Do not interpret revenue mix as market share.

-- 1. Category revenue, gross profit proxy and margin
SELECT oi.Category,
       ROUND(SUM(oi.Line_Net_Sales_USD), 2) AS revenue_usd,
       ROUND(SUM(oi.Line_Net_Sales_USD - oi.Line_Cost_USD), 2) AS gross_profit_proxy_usd,
       ROUND(100.0 * SUM(oi.Line_Net_Sales_USD - oi.Line_Cost_USD)
             / NULLIF(SUM(oi.Line_Net_Sales_USD), 0), 1) AS gross_margin_proxy_pct
FROM order_items oi
JOIN orders o ON o.Order_ID = oi.Order_ID
WHERE LOWER(o.Order_Status) <> 'cancelled'
GROUP BY oi.Category
ORDER BY revenue_usd DESC;

-- 2. Monthly revenue trend
SELECT strftime('%Y-%m', o.Order_Date) AS sales_month,
       ROUND(SUM(oi.Line_Net_Sales_USD), 2) AS revenue_usd
FROM orders o
JOIN order_items oi ON oi.Order_ID = o.Order_ID
WHERE LOWER(o.Order_Status) <> 'cancelled'
GROUP BY sales_month
ORDER BY sales_month;

-- 3. Customer repeat purchase behaviour
WITH customer_orders AS (
  SELECT Customer_ID, COUNT(DISTINCT Order_ID) AS order_count
  FROM orders
  WHERE LOWER(Order_Status) <> 'cancelled'
  GROUP BY Customer_ID
)
SELECT COUNT(*) AS purchasing_customers,
       SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*),0), 1) AS repeat_buyer_rate_pct
FROM customer_orders;

-- 4. Regional demand and average order value
SELECT Region,
       COUNT(DISTINCT o.Order_ID) AS orders,
       ROUND(SUM(oi.Line_Net_Sales_USD),2) AS revenue_usd,
       ROUND(SUM(oi.Line_Net_Sales_USD) / NULLIF(COUNT(DISTINCT o.Order_ID),0),2) AS merchandise_aov_usd
FROM orders o JOIN order_items oi ON oi.Order_ID=o.Order_ID
WHERE LOWER(o.Order_Status) <> 'cancelled'
GROUP BY Region ORDER BY revenue_usd DESC;

-- 5. Competitor price, promotion, delivery and rating positioning
SELECT Competitor_Name,
       ROUND(AVG(Competitor_Price_Index_vs_Our_Avg),3) AS price_index,
       ROUND(AVG(Promo_Discount_Pct),1) AS average_promo_discount_pct,
       ROUND(AVG(Estimated_Shipping_Days),1) AS estimated_shipping_days,
       ROUND(AVG(Average_Review_Rating),2) AS average_review_rating
FROM competitor_market
GROUP BY Competitor_Name
ORDER BY average_review_rating DESC;

-- 6. Campaign channel efficiency (directional, attributed data only)
SELECT Marketing_Channel,
       ROUND(SUM(Spend_USD),2) AS spend_usd,
       ROUND(SUM(Attributed_Revenue_USD),2) AS attributed_revenue_usd,
       ROUND(SUM(Attributed_Revenue_USD)/NULLIF(SUM(Spend_USD),0),2) AS blended_roas,
       SUM(Attributed_Orders) AS attributed_orders,
       ROUND(SUM(Spend_USD)/NULLIF(SUM(Attributed_Orders),0),2) AS cost_per_attributed_order_usd
FROM marketing_campaigns
GROUP BY Marketing_Channel
ORDER BY blended_roas DESC;

-- 7. Delivery reliability and customer experience
SELECT Shipping_Method,
       COUNT(*) AS delivered_orders,
       ROUND(100.0*AVG(CASE WHEN Actual_Delivery_Days > Promised_Delivery_Days THEN 1.0 ELSE 0.0 END),1) AS late_delivery_pct,
       ROUND(AVG(Customer_Satisfaction_1to5),2) AS average_satisfaction
FROM orders
WHERE LOWER(Order_Status)='delivered'
  AND Actual_Delivery_Days IS NOT NULL
GROUP BY Shipping_Method;

-- 8. Acquisition-channel customer segmentation and value
WITH customer_value AS (
  SELECT c.Customer_ID, c.Acquisition_Channel,
         COUNT(DISTINCT o.Order_ID) AS order_count,
         SUM(oi.Line_Net_Sales_USD) AS revenue_usd
  FROM customers c
  JOIN orders o ON o.Customer_ID=c.Customer_ID
  JOIN order_items oi ON oi.Order_ID=o.Order_ID
  WHERE LOWER(o.Order_Status)<>'cancelled'
  GROUP BY c.Customer_ID, c.Acquisition_Channel
)
SELECT Acquisition_Channel,
       COUNT(*) AS purchasing_customers,
       SUM(order_count) AS orders,
       ROUND(SUM(revenue_usd),2) AS revenue_usd,
       ROUND(AVG(revenue_usd),2) AS revenue_per_purchasing_customer_usd,
       ROUND(100.0*SUM(CASE WHEN order_count>1 THEN 1 ELSE 0 END)/COUNT(*),1) AS repeat_buyer_rate_pct
FROM customer_value
GROUP BY Acquisition_Channel
ORDER BY revenue_usd DESC;
