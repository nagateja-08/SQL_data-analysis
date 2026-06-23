1. What is the total revenue generated?
SELECT SUM(Amount) AS TotalRevenue
FROM customer360_data;

Concept: SUM()

2. How many unique customers are there?
SELECT COUNT(DISTINCT CustomerID) AS TotalCustomers
FROM customer360_data;

Concept: COUNT(), DISTINCT

3. Who are the Top 10 customers by spending?
SELECT CustomerID,
       Name,
       SUM(Amount) AS TotalSpent
FROM customer360_data
GROUP BY CustomerID, Name
ORDER BY TotalSpent DESC
LIMIT 10;

Concept: GROUP BY, ORDER BY

4. Which city generates the highest revenue?
SELECT City,
       SUM(Amount) AS Revenue
FROM customer360_data
GROUP BY City
ORDER BY Revenue DESC;

Concept: GROUP BY

5. Which city has the highest number of customers?
SELECT City,
       COUNT(DISTINCT CustomerID) AS CustomerCount
FROM customer360_data
GROUP BY City
ORDER BY CustomerCount DESC;

Concept: COUNT(), DISTINCT

6. Which product is sold the most?
SELECT Product,
       COUNT(*) AS TotalOrders
FROM customer360_data
GROUP BY Product
ORDER BY TotalOrders DESC;

Concept: COUNT(), GROUP BY

7. Which product generates the highest revenue?
SELECT Product,
       SUM(Amount) AS Revenue
FROM customer360_data
GROUP BY Product
ORDER BY Revenue DESC;

Concept: SUM(), GROUP BY

8. What is the average order value?
SELECT ROUND(AVG(Amount),2) AS AvgOrderValue
FROM customer360_data;

Concept: AVG()

9. Which payment mode is most preferred?
SELECT Mode,
       COUNT(*) AS Transactions
FROM customer360_data
GROUP BY Mode
ORDER BY Transactions DESC;

Concept: GROUP BY

10. What is the transaction success rate?
SELECT Status,
       COUNT(*) AS TotalTransactions
FROM customer360_data
GROUP BY Status;

Concept: GROUP BY

11. Segment customers into Gold, Silver and Bronze.
SELECT CustomerID,
       Name,
       SUM(Amount) AS TotalSpent,
       CASE
            WHEN SUM(Amount) > 100000 THEN 'Gold'
            WHEN SUM(Amount) > 50000 THEN 'Silver'
            ELSE 'Bronze'
       END AS Segment
FROM customer360_data
GROUP BY CustomerID, Name;

Concept: CASE WHEN

12. Find customers spending above average.
SELECT CustomerID,
       Name,
       SUM(Amount) AS TotalSpent
FROM customer360_data
GROUP BY CustomerID, Name
HAVING SUM(Amount) >
(
     SELECT AVG(Amount)
     FROM customer360_data
);

Concept: HAVING, Subquery

13. Rank customers based on spending.
SELECT CustomerID,
       Name,
       SUM(Amount) AS Revenue,
       RANK() OVER(
           ORDER BY SUM(Amount) DESC
       ) AS CustomerRank
FROM customer360_data
GROUP BY CustomerID, Name;

Concept: Window Function, RANK()

14. Find the Top Customer in Each City.
SELECT *
FROM
(
    SELECT City,
           CustomerID,
           Name,
           SUM(Amount) AS Revenue,
           RANK() OVER(
               PARTITION BY City
               ORDER BY SUM(Amount) DESC
           ) AS rnk
    FROM customer360_data
    GROUP BY City, CustomerID, Name
) t
WHERE rnk = 1;

Concept: PARTITION BY, RANK()

15. Revenue by Age Group.
SELECT
CASE
    WHEN Age BETWEEN 18 AND 25 THEN '18-25'
    WHEN Age BETWEEN 26 AND 35 THEN '26-35'
    WHEN Age BETWEEN 36 AND 50 THEN '36-50'
    ELSE '50+'
END AS AgeGroup,
SUM(Amount) AS Revenue
FROM customer360_data
GROUP BY AgeGroup;

Concept: CASE, GROUP BY