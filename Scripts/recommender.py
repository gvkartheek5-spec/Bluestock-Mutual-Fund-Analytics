import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

# Load datasets
fund_data = pd.read_csv(
    DATA_DIR / "1788499983024-b042c300-01_fund_master.csv"
)

risk_metrics = pd.read_csv(
    REPORT_DIR / "var_cvar_report.csv"
)

# Merge datasets
fund_risk_data = fund_data.merge(
    risk_metrics,
    on="amfi_code",
    how="inner"
)

# Risk appetite mapping
risk_mapping = {
    "Conservative": ["Low"],
    "Moderate": ["Moderate"],
    "Aggressive": ["High", "Very High", "Moderately High"]
}

def recommend_funds(risk_appetite):
    if risk_appetite not in risk_mapping:
        raise ValueError(
            "Choose Conservative, Moderate, or Aggressive."
        )

    allowed_categories = risk_mapping[risk_appetite]

    recommendations = fund_risk_data[
        fund_risk_data["risk_category"].isin(allowed_categories)
    ].copy()

    recommendations = recommendations.sort_values(
        by="VaR_95",
        ascending=False
    )

    return recommendations[
        ["amfi_code", "scheme_name",
         "risk_category", "VaR_95", "CVaR_95"]
    ].head(3)


if __name__ == "__main__":
    for appetite in risk_mapping:
        print(f"\n{appetite.upper()} INVESTOR")
        print(recommend_funds(appetite).to_string(index=False))