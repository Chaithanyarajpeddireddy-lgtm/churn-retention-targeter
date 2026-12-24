"""Pick a churn cut-off by campaign value, then rank active customers to contact."""
import argparse
from google.cloud import bigquery

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("--project", required=True)
ap.add_argument("--dataset", default="auraretail_ds")
ap.add_argument("--location", default="US")
ap.add_argument("--offer-cost", type=float, default=20)
ap.add_argument("--save-rate", type=float, default=0.30)
ap.add_argument("--customer-value", type=float, default=200)
ap.add_argument("--out", default="retention_targets.csv")
a = ap.parse_args()

client = bigquery.Client(project=a.project, location=a.location)
model = f"`{a.project}.{a.dataset}.churn_boosted_tree_v1`"

# 1. Choose the cut-off with the highest campaign value on evaluation data
roc = client.query(f"SELECT * FROM ML.ROC_CURVE(MODEL {model})").to_dataframe()
roc["campaign_value"] = (
    roc.true_positives * a.save_rate * a.customer_value
    - (roc.true_positives + roc.false_positives) * a.offer_cost
)
best = roc.loc[roc.campaign_value.idxmax()]
print(best[["threshold", "recall", "true_positives", "false_positives", "campaign_value"]])

# 2. Rank active customers at or above the cut-off
targets = client.query(f"""
SELECT customer_id, net_lifetime_spend_usd, p.prob AS risk_score,
       ROUND(p.prob * net_lifetime_spend_usd, 2) AS priority_score
FROM ML.PREDICT(MODEL {model},
     (SELECT * FROM `{a.project}.{a.dataset}.v_customer_churn_features` WHERE churned = 0)),
     UNNEST(predicted_churned_probs) AS p
WHERE p.label = 1 AND p.prob >= {float(best.threshold)}
ORDER BY priority_score DESC
""").to_dataframe()
targets.to_csv(a.out, index=False)
print(f"Customers to target: {len(targets)} (saved to {a.out})")
