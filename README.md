Bluestock Mutual Fund Analytics

Data Analytics Internship Project | Bluestock

Project Role: Data Analytics Project Intern
Project Duration: 19 December 2026 – 5 January 2027
Tools: Python, Pandas, NumPy, SQL, SQLite, Jupyter Notebook, Power BI

---

1. Project Overview

The Bluestock Mutual Fund Analytics project focuses on analyzing the Indian mutual fund industry using data analytics techniques.

The project involves collecting and validating mutual fund datasets, cleaning and transforming data, storing processed information in an SQLite database, performing exploratory data analysis, calculating fund performance and risk metrics, and developing interactive Power BI dashboards.

The objective is to generate meaningful insights into mutual fund performance, investor behaviour, industry trends, and SIP investments.

2. Project Objectives

- Perform data ingestion and preprocessing.
- Validate mutual fund schemes using AMFI codes.
- Clean and organize investor transaction and portfolio datasets.
- Develop an SQLite database for structured data storage.
- Perform exploratory data analysis (EDA).
- Calculate mutual fund performance and risk metrics.
- Conduct advanced financial analytics.
- Build interactive Power BI dashboards.
- Generate actionable insights from mutual fund data.

3. Technologies Used

Technology| Purpose
Python| Data processing and analysis
Pandas| Data cleaning and manipulation
NumPy| Numerical calculations
Matplotlib / Seaborn| Data visualization
SQL| Data querying and analysis
SQLite| Database management
Jupyter Notebook| Exploratory and financial analysis
Power BI| Interactive dashboards
Git & GitHub| Version control and project hosting

4. Project Folder Structure

Bluestock-Mutual-Fund-Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── Scripts/
│   ├── data_ingestion.py
│   ├── Fetch_five_schemes.py
│   ├── Fund_master_analysis.py
│   ├── Live_nav_fetch.py
│   └── Scheme_validation.py
│
├── Database/
│   ├── bluestock_mf.db
│   ├── schema.sql
│   └── queries.sql
│
├── Notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Performance_analytics.ipynb
│   └── Advanced_Analytics.ipynb
│
├── Reports/
│   ├── EDA_charts/
│   ├── Alpha_beta.csv
│   ├── Fund_scorecard.csv
│   ├── Benchmark_comparision_chart.png
│   └── Day1_data_quality_report.md
│
├── Dashboard/
│   ├── Bluestock_Mutual_Fund_Analytics.pbix
│   └── Dashboard_Screenshots/
│
├── Requirements.txt
└── README.md

Note: The structure above represents the main project components. Individual filenames may vary slightly in the repository.

5. Data Processing and ETL

The project includes data ingestion, validation, cleaning, and transformation activities.

Data preparation activities

- Inspected raw datasets for dimensions, columns, data types, missing values, and duplicates.
- Validated AMFI scheme codes against NAV history.
- Identified missing AMFI codes.
- Cleaned investor transaction records.
- Cleaned portfolio holdings.
- Processed historical NAV data.
- Exported cleaned datasets for further analysis.

Processed datasets

- "amfi_validation.csv"
- "clean_investor_transactions.csv"
- "clean_portfolio_holdings.csv"
- "missing_amfi_codes.csv"
- "nav_history_cleaned.csv"

6. SQLite Database and SQL Analysis

An SQLite database was created to store and analyze the processed datasets.

Database: "bluestock_mf.db"

Main database tables

- amfi_validation
- clean_investor_transactions
- clean_portfolio_holdings
- missing_amfi_codes
- nav_history_cleaned

SQL concepts implemented

- SELECT statements and filtering
- Aggregate functions
- GROUP BY and ORDER BY
- JOIN operations
- Subqueries
- Common Table Expressions (CTEs)
- Window functions
- Ranking functions
- Running totals
- Monthly transaction analysis
- Investor and fund-level analysis

Indexes were also created to support commonly used queries.

7. Exploratory Data Analysis (EDA)

EDA was performed using Python and Jupyter Notebook.

The analysis includes:

- Dataset structure and quality analysis
- Mutual fund category analysis
- Fund house analysis
- Investor demographic analysis
- Transaction distribution
- SIP and industry trend analysis
- Data visualization using charts

8. Mutual Fund Performance Analytics

Performance analytics were conducted to evaluate mutual fund returns and risk.

Metrics analyzed

- 1-Year CAGR
- 3-Year CAGR
- 5-Year CAGR
- Annualized Returns
- Volatility
- Sharpe Ratio
- Sortino Ratio
- Alpha
- Beta
- R-Squared
- Maximum Drawdown

A fund scorecard was also developed using performance and risk-related indicators to compare mutual fund schemes.

9. Advanced Analytics

Advanced financial analysis includes:

- Value at Risk (VaR)
- Conditional Value at Risk (CVaR)
- Monte Carlo Simulation
- Risk comparison
- Markowitz Efficient Frontier

These techniques help evaluate potential risk and understand the relationship between investment returns and risk.

10. Power BI Dashboard

An interactive Power BI dashboard was developed to present mutual fund industry insights.

Dashboard Pages

1. Industry Overview

- Total AUM
- Total SIP Inflows
- Total Investors
- Total Schemes
- Industry AUM trends
- AMC-wise AUM analysis

2. Fund Performance

- Risk vs Return Analysis
- Mutual Fund Return Comparison
- Fund Performance Scorecard
- Benchmark Index Performance
- Fund-level NAV drill-through

3. Investor Analytics

- Investor distribution by age group
- Gender distribution
- State-wise investment distribution
- City-tier analysis
- Income group analysis
- Transaction type distribution

4. SIP & Market Trends

- Monthly SIP inflow trends
- Active SIP accounts
- Category-wise net inflows
- Industry AUM growth
- SIP year-on-year growth

Interactive slicers and tooltips support further exploration of the dashboard.

11. How to Run the Project

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to the project directory

cd Bluestock-Mutual-Fund-Analytics

Step 3: Create a virtual environment

python -m venv venv

Step 4: Activate the environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

Step 5: Install dependencies

pip install -r Requirements.txt

Step 6: Explore the notebooks

Open Jupyter Notebook:

jupyter notebook

Navigate to the "Notebooks" folder and open the required notebook.

Step 7: Open the Power BI Dashboard

Open the ".pbix" file in Power BI Desktop to explore the interactive dashboards.

Note: The original datasets may be required to reproduce the analysis. Make sure the data files are available in the expected folder locations before running the scripts and notebooks.

12. Key Deliverables

- Python data processing and validation scripts
- Cleaned and processed datasets
- SQLite database and SQL queries
- Exploratory Data Analysis notebook
- Performance Analytics notebook
- Advanced Analytics notebook
- Fund performance scorecard
- Financial analysis reports and charts
- Interactive Power BI dashboard
- Project documentation and presentation

13. Conclusion

The Bluestock Mutual Fund Analytics project demonstrates the application of data analytics techniques to mutual fund industry datasets.

By combining Python, SQL, SQLite, Jupyter Notebook, financial performance analysis, and Power BI, the project provides insights into mutual fund performance, investor behaviour, risk indicators, and market trends.

This project strengthened practical skills in data preparation, database management, exploratory analysis, financial analytics, and dashboard development.

---

Project: Bluestock Mutual Fund Analytics
Role: Data Analytics Project Intern
Organization: Bluestock

Developed as part of the Bluestock Data Analytics Internship Project.
