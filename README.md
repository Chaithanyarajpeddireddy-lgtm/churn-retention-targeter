# Churn Retention Targeter

My Skill-Ville (Code Vipassana Season 17) challenge submission. It extends Project 1 (Agentic Data Scientist) to answer: **which active customers should get a retention offer?**

## What I added
- A churn cut-off chosen by estimated campaign value instead of a default.
- A ranked list of active customers: `priority_score = risk_score x lifetime spend`.
- An [Agent Skill](.agents/skills/churn-retention-targeter/SKILL.md) and a [script](scripts/retention_targets.py).

## Results
Assumptions: offer cost $20, save rate 30%, saved customer worth $200.

| Item | Value |
|---|---|
| Chosen cut-off | 0.572 |
| Recall at cut-off | 0.71 |
| Churners caught / false alarms (evaluation data) | 142 / 79 |
| Estimated campaign value (evaluation data) | $4,100 |
| Active customers to target | 313 |

`campaign value = churners caught x 0.30 x 200 - customers contacted x 20`

### Models from the lab
| Model | Precision | Recall | Accuracy | F1 | ROC AUC |
|---|---|---|---|---|---|
| BigQuery DataFrames XGBoost (no class weights) | 0.84 | 0.62 | 0.90 | 0.71 | 0.92 |
| BigQuery ML boosted tree (class weights) | 0.59 | 0.76 | 0.85 | 0.66 | 0.88 |

The two use different features and data splits, so this is not an exact comparison. The targeter uses the second model.

![Exploratory analysis](images/eda.png)
![Top churn drivers](images/churn_drivers.png)
![30-day revenue forecast](images/revenue_forecast.png)

## Run it
1. Complete the [base lab](https://github.com/AbiramiSukumaran/project-01-data-science-agent) through Stage 4.
2. `pip install -r requirements.txt`
3. `gcloud auth application-default login`
4. `python scripts/retention_targets.py --project YOUR_PROJECT_ID`

The logic was run as a notebook cell; the script packages the same steps.

## Changes to the lab notebook
`XGBClassifier` in BigQuery DataFrames rejected `auto_class_weights`, so I removed it and used `max_iterations=40`.

## Limitations
- The data is synthetic.
- The cost, save rate and customer value are assumptions.
- The cut-off was picked and valued on the same evaluation data, so $4,100 is likely optimistic.

## Credits
Built on [project-01-data-science-agent](https://github.com/AbiramiSukumaran/project-01-data-science-agent) by Abirami Sukumaran (Apache 2.0). The notebook comes from that project, with my changes.
