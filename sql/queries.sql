-- Top 5 Funds by AUM

SELECT *
FROM fact_aum
ORDER BY aum DESC
LIMIT 5;

-- Average NAV by Month

SELECT
strftime('%Y-%m',date) month,
AVG(nav)
FROM fact_nav
GROUP BY month;

-- SIP YoY Growth

SELECT year,
SUM(amount)
FROM fact_transactions
WHERE transaction_type='SIP'
GROUP BY year;

-- Transactions by State

SELECT state,
COUNT(*)
FROM fact_transactions
GROUP BY state;

-- Expense Ratio < 1

SELECT *
FROM fact_performance
WHERE expense_ratio < 1;

-- Additional Queries

SELECT category,COUNT(*) FROM dim_fund GROUP BY category;

SELECT fund_house,AVG(nav)
FROM fact_nav
GROUP BY fund_house;

SELECT risk_category,COUNT(*)
FROM dim_fund
GROUP BY risk_category;

SELECT MAX(nav),MIN(nav)
FROM fact_nav;

SELECT transaction_type,
SUM(amount)
FROM fact_transactions
GROUP BY transaction_type;
