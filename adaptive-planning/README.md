# Workday Adaptive Planning: Python and machine learning labs

FP&A, budgeting, forecasting and workforce planning models in Workday Adaptive Planning.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 1. Adaptive Planning: revenue forecast vs the usual "last year + 5%" budget

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/01_adaptive_revenue_forecast.ipynb)

![Adaptive Planning: revenue forecast vs the usual "last year + 5%" budget](images/01_adaptive_revenue_forecast.png)

## 2. Adaptive Planning workforce: attrition risk vs a flat attrition assumption

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/02_adaptive_workforce_attrition.ipynb)

![Adaptive Planning workforce: attrition risk vs a flat attrition assumption](images/02_adaptive_workforce_attrition.png)

## 11. Adaptive Planning: checking the Workday to Adaptive personnel load

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/11_adaptive_personnel_load_check.ipynb)

Method: field-by-field reconciliation, plus fuzzy matching (difflib) to suggest mappings for job titles that are not in the mapping table.

![Adaptive Planning: checking the Workday to Adaptive personnel load](images/11_adaptive_personnel_load_check.png)

## 12. Adaptive Planning: which cost centers always over-forecast

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/12_adaptive_forecast_bias.ipynb)

Method: forecast error by version, and bias per cost center across all four versions. A cost center is a consistent over-forecaster if every version is above actual and the average bias is over 3%.

![Adaptive Planning: which cost centers always over-forecast](images/12_adaptive_forecast_bias.png)

## 13. Adaptive Planning: shared IT cost by headcount vs by real usage

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/13_adaptive_usage_allocation.ipynb)

Method: regression R-squared to test which driver explains each service's cost, then a usage-based allocation compared with the headcount allocation.

![Adaptive Planning: shared IT cost by headcount vs by real usage](images/13_adaptive_usage_allocation.png)

## 14. Adaptive Planning: catching fat-finger errors in budget submissions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/14_adaptive_submission_errors.ipynb)

Method: robust z-score (median and MAD) on the log ratio of budget to last year, plus one rule for "one month holds most of the year". I plant 40 errors and check how many it catches.

![Adaptive Planning: catching fat-finger errors in budget submissions](images/14_adaptive_submission_errors.png)

## 15. Adaptive Planning workforce: how late will open roles really start

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/15_adaptive_tbh_slippage.ipynb)

![Adaptive Planning workforce: how late will open roles really start](images/15_adaptive_tbh_slippage.png)

## 16. Adaptive Planning workforce: a range for personnel cost, not one number

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/16_adaptive_workforce_cost_range.ipynb)

Method: Monte Carlo, 5,000 runs of the full year. Then a tornado chart that moves one input at a time to show which one matters most.

![Adaptive Planning workforce: a range for personnel cost, not one number](images/16_adaptive_workforce_cost_range.png)

## 17. Adaptive Planning: backtracing a model you didn't build

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/17_adaptive_model_backtrace.ipynb)

Method: read every formula, pull out the account references, and build a graph with networkx (pre-installed in Colab). Then find chain depth, the most-used accounts, unused accounts and circular references.

![Adaptive Planning: backtracing a model you didn't build](images/17_adaptive_model_backtrace.png)

## 18. Adaptive Planning: what a price increase really does to revenue

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/18_adaptive_price_elasticity.ipynb)

Method: log-log regression per product. The slope is the elasticity. Then I compare a +5% price plan with flat volume vs with the measured volume response.

![Adaptive Planning: what a price increase really does to revenue](images/18_adaptive_price_elasticity.png)

## 19. Workday Financials to Adaptive: reconciling the actuals load

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/19_workday_adaptive_actuals_recon.ipynb)

Method: reconcile at Adaptive account x level x period, then test each break against the five known causes and build a bridge from the Workday total to the Adaptive total.

![Workday Financials to Adaptive: reconciling the actuals load](images/19_workday_adaptive_actuals_recon.png)

## 33. Spreading an annual budget into months

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/33_adaptive_budget_spread_shapes.ipynb)

Method: turn each line's history into a 12-month shape, group similar shapes with K-Means, and use the group's average shape as the spread. The number of groups is the one that spreads year 2 best. Then I test four spread methods on year 3, which the model has not seen.

![Spreading an annual budget into months](images/33_adaptive_budget_spread_shapes.png)

[Back to all labs](../README.md)
