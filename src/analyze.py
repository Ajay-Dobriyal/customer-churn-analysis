from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(13)
    n = 1200
    contract = rng.choice(["Month-to-month", "One year", "Two year"], n, p=[.55, .28, .17])
    tenure = rng.integers(1, 73, n)
    charge = np.round(rng.normal(72, 22, n).clip(20, 160), 2)
    support = rng.poisson(1.1 + (charge > 100) * .5, n)
    logit = -2.0 + .045 * (charge - 70) - .035 * tenure + .75 * (contract == "Month-to-month") + .30 * support
    probability = 1 / (1 + np.exp(-logit))
    df = pd.DataFrame({"contract": contract, "tenure_months": tenure, "monthly_charge": charge, "support_contacts": support, "churned": rng.random(n) < probability})
    df["tenure_band"] = pd.cut(df.tenure_months, [0, 6, 12, 24, 48, 72], labels=["0-6", "7-12", "13-24", "25-48", "49-72"])
    summary = pd.DataFrame([{"customers": len(df), "churn_rate": df.churned.mean(), "avg_monthly_charge": df.monthly_charge.mean()}])
    by_contract = df.groupby("contract", observed=True, as_index=False).agg(customers=("churned", "size"), churn_rate=("churned", "mean"), avg_charge=("monthly_charge", "mean"), avg_support_contacts=("support_contacts", "mean"))
    by_tenure = df.groupby("tenure_band", observed=True, as_index=False).agg(customers=("churned", "size"), churn_rate=("churned", "mean"))
    OUT.mkdir(exist_ok=True)
    summary.to_csv(OUT / "overall_kpis.csv", index=False)
    by_contract.to_csv(OUT / "churn_by_contract.csv", index=False)
    by_tenure.to_csv(OUT / "churn_by_tenure.csv", index=False)
    ax = by_contract.plot.bar(x="contract", y="churn_rate", legend=False, title="Churn rate by contract (synthetic)", color="#4c78a8")
    ax.set_ylabel("Churn rate")
    ax.tick_params(axis="x", rotation=20)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "churn_by_contract.png", dpi=150)
    plt.close(ax.figure)
    print(summary.to_string(index=False))
    print("\nChurn by contract:\n", by_contract.to_string(index=False))


if __name__ == "__main__":
    main()
