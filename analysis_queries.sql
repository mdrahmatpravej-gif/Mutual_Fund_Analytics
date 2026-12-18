
-- 1. Total Mutual Funds
SELECT COUNT(*) AS total_funds
FROM fund_master;

-- 2. Total NAV Records
SELECT COUNT(*) AS total_nav_records
FROM nav_history;

-- 3. Top 10 Latest NAV Records
SELECT *
FROM nav_history
ORDER BY date DESC
LIMIT 10;

-- 4. Fund House Count
SELECT fund_house, COUNT(*) AS total_funds
FROM fund_master
GROUP BY fund_house
ORDER BY total_funds DESC;
