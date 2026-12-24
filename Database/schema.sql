-- Bluestock Mutual Fund Analytics
-- Database Schema Design

CREATE TABLE IF NOT EXISTS clean_investor_transactions (
    investor_id TEXT,
    transaction_date TEXT,
    amfi_code INTEGER,
    transaction_type TEXT,
    amount_inr INTEGER,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh REAL,
    payment_mode TEXT,
    kyc_status TEXT
);

CREATE TABLE IF NOT EXISTS clean_portfolio_holdings (
    amfi_code INTEGER,
    stock_symbol TEXT,
    stock_name TEXT,
    sector TEXT,
    weight_pct REAL,
    market_value_cr REAL,
    current_price_inr REAL,
    portfolio_date TEXT
);

-- Create indexes for faster queries

CREATE INDEX IF NOT EXISTS idx_investor_id
ON clean_investor_transactions(investor_id);

CREATE INDEX IF NOT EXISTS idx_transaction_date
ON clean_investor_transactions(transaction_date);

CREATE INDEX IF NOT EXISTS idx_portfolio_amfi
ON clean_portfolio_holdings(amfi_code);

CREATE INDEX IF NOT EXISTS idx_portfolio_date
ON clean_portfolio_holdings(portfolio_date);