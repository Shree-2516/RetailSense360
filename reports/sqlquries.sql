select * from cleaned_data

--rename 
ALTER TABLE cleaned_data
RENAME COLUMN "purchase_amount_(usd)" TO purchase_amount;

--Total revenue by gender
SELECT gender, 
       SUM("purchase_amount_(usd)") AS revenue
FROM cleaned_data
GROUP BY gender;

--Customers who used discount but spent above average
SELECT customer_id, purchase_amount
FROM cleaned_data
WHERE discount_applied = 'Yes'
AND purchase_amount >= (
    SELECT AVG(purchase_amount) FROM cleaned_data
);

--Top 5 products by highest average rating
SELECT item_purchased,
       ROUND(AVG(review_rating::numeric),2) AS avg_rating
FROM cleaned_data
GROUP BY item_purchased
ORDER BY avg_rating DESC
LIMIT 5;

--Average purchase amount by shipping type
SELECT shipping_type,
       ROUND(AVG(purchase_amount),2) AS avg_spend
FROM cleaned_data
WHERE shipping_type IN ('Standard','Express')
GROUP BY shipping_type;

--Subscribers vs non-subscribers spending
SELECT subscription_status,
       COUNT(customer_id) AS total_customers,
       ROUND(AVG(purchase_amount),2) AS avg_spend,
       ROUND(SUM(purchase_amount),2) AS total_revenue
FROM cleaned_data
GROUP BY subscription_status
ORDER BY total_revenue DESC;

--Top 5 products with highest discount usage %
SELECT item_purchased,
       ROUND(100.0 * SUM(CASE WHEN discount_applied = 'Yes' THEN 1 ELSE 0 END)/COUNT(*),2) AS discount_rate
FROM cleaned_data
GROUP BY item_purchased
ORDER BY discount_rate DESC
LIMIT 5;

--Customer segmentation (New / Returning / Loyal)
WITH customer_type AS (
    SELECT customer_id, previous_purchases,
    CASE 
        WHEN previous_purchases = 1 THEN 'New'
        WHEN previous_purchases BETWEEN 2 AND 10 THEN 'Returning'
        ELSE 'Loyal'
    END AS segment
    FROM cleaned_data
)
SELECT segment, COUNT(*) AS total_customers
FROM customer_type
GROUP BY segment;

--Top 3 products per category
WITH item_counts AS (
    SELECT category, item_purchased,
           COUNT(*) AS total_orders,
           ROW_NUMBER() OVER (PARTITION BY category ORDER BY COUNT(*) DESC) AS rank
    FROM cleaned_data
    GROUP BY category, item_purchased
)
SELECT * 
FROM item_counts
WHERE rank <= 3;

--Repeat buyers vs subscription
SELECT subscription_status,
       COUNT(*) AS repeat_buyers
FROM cleaned_data
WHERE previous_purchases > 5
GROUP BY subscription_status;

--Revenue by age group
SELECT age,
       SUM(purchase_amount) AS total_revenue
FROM cleaned_data
GROUP BY age
ORDER BY total_revenue DESC;

--Revenue by category
SELECT category,
       SUM(purchase_amount) AS total_revenue
FROM cleaned_data
GROUP BY category
ORDER BY total_revenue DESC;

--Top 5 revenue-generating locations
SELECT location,
       SUM(purchase_amount) AS revenue
FROM cleaned_data
GROUP BY location
ORDER BY revenue DESC
LIMIT 5;

--Average spend by age
SELECT age,
       ROUND(AVG(purchase_amount),2) AS avg_spend
FROM cleaned_data
GROUP BY age
ORDER BY avg_spend DESC;

--Sales by season
SELECT season,
       SUM(purchase_amount) AS total_sales
FROM cleaned_data
GROUP BY season
ORDER BY total_sales DESC;

--Top 5 high-value customers
SELECT customer_id,
       SUM(purchase_amount) AS total_spent
FROM cleaned_data
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 5;

--Impact of promo code on spending
SELECT promo_code_used,
       ROUND(AVG(purchase_amount),2) AS avg_spend
FROM cleaned_data
GROUP BY promo_code_used;

--Revenue by payment method
SELECT payment_method,
       SUM(purchase_amount) AS revenue
FROM cleaned_data
GROUP BY payment_method
ORDER BY revenue DESC;

--Average rating by category
SELECT category,
       ROUND(AVG(review_rating::numeric),2) AS avg_rating
FROM cleaned_data
GROUP BY category
ORDER BY avg_rating DESC;

--Most used shipping type
SELECT shipping_type,
       COUNT(*) AS total_orders
FROM cleaned_data
GROUP BY shipping_type
ORDER BY total_orders DESC;

--Highest frequency buyers
SELECT customer_id,
       frequency_of_purchases
FROM cleaned_data
ORDER BY frequency_of_purchases DESC
LIMIT 10;

--Running total revenue (Window Function)
SELECT customer_id,
       purchase_amount,
       SUM(purchase_amount) OVER (ORDER BY customer_id) AS running_total
FROM cleaned_data;

--Rank customers by spending
SELECT customer_id,
       SUM(purchase_amount) AS total_spent,
       RANK() OVER (ORDER BY SUM(purchase_amount) DESC) AS rank
FROM cleaned_data
GROUP BY customer_id;

--Compare current vs previous purchase (LAG)
SELECT customer_id,
       purchase_amount,
       LAG(purchase_amount) OVER (PARTITION BY customer_id ORDER BY previous_purchases) AS prev_purchase
FROM cleaned_data;


SELECT customer_id, COUNT(*)
FROM cleaned_data
GROUP BY customer_id
ORDER BY COUNT(*) DESC;

--Category with most repeat customers
SELECT category,
       COUNT(*) AS repeat_customers
FROM cleaned_data
WHERE previous_purchases > 5
GROUP BY category
ORDER BY repeat_customers DESC;

--Best category-season combination
SELECT category, season,
       SUM(purchase_amount) AS revenue
FROM cleaned_data
GROUP BY category, season
ORDER BY revenue DESC
LIMIT 10;