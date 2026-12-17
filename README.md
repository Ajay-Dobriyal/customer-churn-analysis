# Customer Churn Analysis

A reproducible retention analysis using fictional customer records. The project explores how contract type, tenure, and support contacts vary with churn; it is descriptive, not a production prediction model.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

Outputs are written to `outputs/`: an overall KPI summary, churn by contract and tenure band, and a chart. The generator is deterministic and uses synthetic data only.

## Questions and metrics
What is the overall churn rate? How does it differ by contract and tenure? Which customer segments merit further investigation? Metrics include churn rate, customer count, average monthly charge, and support contacts. Segment differences are associations, not causal findings.
