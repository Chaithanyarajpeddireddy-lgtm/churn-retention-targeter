---
name: churn-retention-targeter
description: Choose a churn cut-off by campaign value and rank active AuraRetail customers to contact, using the BigQuery ML churn model. Use when asked who to target with a retention offer or which churn threshold to use.
---

# Churn retention targeter

## Needs
- BigQuery model `churn_boosted_tree_v1` and view `v_customer_churn_features` (from the base lab).
- `pip install -r requirements.txt` and Google Cloud application default credentials.

## Steps
1. Ask for the offer cost, save rate and value of a saved customer. If unknown, use 20, 0.30 and 200 and say they are assumptions.
2. Run from the repo root:
   `python scripts/retention_targets.py --project PROJECT_ID --offer-cost 20 --save-rate 0.30 --customer-value 200`
3. Report the cut-off, recall, number of customers and the top 10 by priority score.

## Rules
- `risk_score` is a ranking score, not a calibrated probability (the model uses class weights).
- `campaign_value` is an estimate on evaluation data, not measured revenue.
- Do not send offers or change data. This skill only reads and writes a local CSV.
