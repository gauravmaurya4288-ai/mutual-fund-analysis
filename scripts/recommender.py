import pandas as pd

risk = input(
    "Risk Appetite (Low/Moderate/High): "
)

perf = pd.read_csv(
    "data/processed/scheme_performance_clean.csv"
)

filtered = perf[
    perf["risk_grade"]
    .str.contains(
        risk,
        case=False
    )
]

top3 = (
    filtered
    .sort_values(
        "sharpe_ratio",
        ascending=False
    )
    .head(3)
)

print(
    top3[
        [
            "scheme_name",
            "sharpe_ratio",
            "return_3yr_pct",
            "expense_ratio_pct"
        ]
    ]
)