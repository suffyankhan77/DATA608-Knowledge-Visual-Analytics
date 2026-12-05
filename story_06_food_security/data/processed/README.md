# Processed outputs
`state_metrics_2022_2024.csv` joins 51 jurisdictions one-to-one (USDA 2022–24 pooled household rates; ACS 2024 person poverty rates). `correlation_results.csv` contains unweighted Pearson and Spearman coefficients. `provenance.json` records source lineage. Rebuild using `python scripts/analyze_story6.py` from project root. Different periods and denominators limit interpretation; no individual or causal inference.

Additional outputs: nutrition_state_2019.csv, early_childhood_state.csv, adult_outcomes.csv. The correlation results include an exploratory cross-period dietary shortfall comparison (2019 vs 2024). No clinical malnutrition or starvation estimate is implied.
