-- 1. Total number of investors
SELECT COUNT(DISTINCT investor_id) AS total_investors
FROM clean_investor_transactions;

-- 2. Total transaction amount
SELECT SUM(amount_inr) AS total_transaction_amount
FROM clean_investor_transactions;

-- 3. Transactions by transaction type
SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM clean_investor_transactions
GROUP BY transaction_type;

-- 4. State-wise investor analysis
SELECT
    state,
    COUNT(DISTINCT investor_id) AS total_investors,
    SUM(amount_inr) AS total_amount
FROM clean_investor_transactions
GROUP BY state
ORDER BY total_amount DESC;

-- 5. City-tier analysis
SELECT
    city_tier,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_amount
FROM clean_investor_transactions
GROUP BY city_tier;

-- 6. Sector-wise portfolio analysis
SELECT
    sector,
    SUM(market_value_cr) AS total_market_value
FROM clean_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value DESC;

-- 7. Top 10 stock holdings by market value
SELECT
    stock_name,
    sector,
    market_value_cr
FROM clean_portfolio_holdings
ORDER BY market_value_cr DESC
LIMIT 10;
-- 8. JOIN investor transactions with portfolio holdings
SELECT
    t.investor_id,
    t.amfi_code,
    t.transaction_type,
    t.amount_inr,
    p.stock_name,
    p.sector
FROM clean_investor_transactions AS t
INNER JOIN clean_portfolio_holdings AS p
    ON t.amfi_code = p.amfi_code
LIMIT 20;

-- 9. LEFT JOIN to find transactions with matching holdings
SELECT
    t.investor_id,
    t.amfi_code,
    p.stock_name
FROM clean_investor_transactions AS t
LEFT JOIN clean_portfolio_holdings AS p
    ON t.amfi_code = p.amfi_code
LIMIT 20;
-- 10. Investors whose transaction amount is above average
SELECT
    investor_id,
    amount_inr,
    transaction_type
FROM clean_investor_transactions
WHERE amount_inr > (
    SELECT AVG(amount_inr)
    FROM clean_investor_transactions
)
ORDER BY amount_inr DESC;

-- 11. Stocks with market value above average
SELECT
    stock_name,
    sector,
    market_value_cr
FROM clean_portfolio_holdings
WHERE market_value_cr > (
    SELECT AVG(market_value_cr)
    FROM clean_portfolio_holdings
)
ORDER BY market_value_cr DESC;
-- 12. Total investment amount by state using CTE
WITH StateInvestment AS (
    SELECT
        state,
        SUM(amount_inr) AS total_investment
    FROM clean_investor_transactions
    GROUP BY state
)
SELECT *
FROM StateInvestment
ORDER BY total_investment DESC;

-- 13. Portfolio value by sector using CTE
WITH SectorPortfolio AS (
    SELECT
        sector,
        SUM(market_value_cr) AS total_value
    FROM clean_portfolio_holdings
    GROUP BY sector
)
SELECT *
FROM SectorPortfolio
ORDER BY total_value DESC;
-- 14. Rank investors based on transaction amount
SELECT
    investor_id,
    amount_inr,
    RANK() OVER (
        ORDER BY amount_inr DESC
    ) AS transaction_rank
FROM clean_investor_transactions
LIMIT 20;

-- 15. Rank stocks based on market value
SELECT
    stock_name,
    sector,
    market_value_cr,
    DENSE_RANK() OVER (
        ORDER BY market_value_cr DESC
    ) AS stock_rank
FROM clean_portfolio_holdings
LIMIT 20;

-- 16. Calculate running transaction total
SELECT
    investor_id,
    transaction_date,
    amount_inr,
    SUM(amount_inr) OVER (
        ORDER BY transaction_date
    ) AS running_total
FROM clean_investor_transactions
LIMIT 20;
-- 17. Monthly investment trend
SELECT
    substr(transaction_date, 1, 7) AS month,
    SUM(amount_inr) AS total_investment,
    COUNT(*) AS total_transactions
FROM clean_investor_transactions
GROUP BY month
ORDER BY month;

-- 18. Top 5 investors by total investment
SELECT
    investor_id,
    SUM(amount_inr) AS total_investment
FROM clean_investor_transactions
GROUP BY investor_id
ORDER BY total_investment DESC
LIMIT 5;

-- 19. Fund-wise transaction analysis
SELECT
    amfi_code,
    COUNT(*) AS total_transactions,
    SUM(amount_inr) AS total_investment
FROM clean_investor_transactions
GROUP BY amfi_code
ORDER BY total_investment DESC;

-- 20. Portfolio sector allocation percentage
SELECT
    sector,
    SUM(market_value_cr) AS sector_value,
    ROUND(
        SUM(market_value_cr) * 100.0 /
        (SELECT SUM(market_value_cr)
         FROM clean_portfolio_holdings),
        2
    ) AS allocation_percentage
FROM clean_portfolio_holdings
GROUP BY sector
ORDER BY allocation_percentage DESC;