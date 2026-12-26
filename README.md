# AI in ERP and EPM: 48 Python labs for Workday Adaptive Planning, Workday Financials, OneStream, Oracle EPM and FP&A

Hands-on machine learning and data notebooks for finance systems. Each lab takes one real problem from ERP, EPM or FP&A work, builds test data, applies a simple method, and compares it with how the work is usually done.

![Finance AI Lab summary](images/00_summary.png)

## Why I built this

Most AI-in-finance content stays general. I work on Workday Adaptive Planning, Workday Financials, OneStream and Oracle EPM Cloud projects, and the questions I get are specific. Will open roles start on time? Which cost centers always over-forecast? Does the Workday actuals load match Adaptive? Can we catch duplicate invoices that exact matching misses?

Each notebook answers one of those questions with short Python code you can read in a few minutes.

## How to run

1. Click **Open in Colab** next to any lab.
2. Select Runtime > Run all.
3. The notebook builds its own synthetic data with a fixed seed, so you get the same numbers every time. It saves one dashboard image at the end.

No API keys, no logins, no uploads. It only uses libraries that come with Google Colab: pandas, numpy, scikit-learn, matplotlib. Lab 45 also uses DuckDB and installs it if it is missing.

To run locally:

```
pip install -r requirements.txt
jupyter notebook
```

## Research series

Benchmarks and labelled datasets, one study a week: budget error detection, journal review ranking, forecast ranges, personnel plan drift and more. See [research/](research/README.md).

## Labs

### Workday Adaptive Planning

FP&A, budgeting, forecasting and workforce planning models in Workday Adaptive Planning.

| # | Lab | Method | Run |
|---|---|---|---|
| 1 | [Adaptive Planning: revenue forecast vs the usual "last year + 5%" budget](adaptive-planning/01_adaptive_revenue_forecast.ipynb) | Linear regression with seasonality | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/01_adaptive_revenue_forecast.ipynb) |
| 2 | [Adaptive Planning workforce: attrition risk vs a flat attrition assumption](adaptive-planning/02_adaptive_workforce_attrition.ipynb) | Random Forest classifier | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/02_adaptive_workforce_attrition.ipynb) |
| 11 | [Adaptive Planning: checking the Workday to Adaptive personnel load](adaptive-planning/11_adaptive_personnel_load_check.ipynb) | Field reconciliation and fuzzy matching | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/11_adaptive_personnel_load_check.ipynb) |
| 12 | [Adaptive Planning: which cost centers always over-forecast](adaptive-planning/12_adaptive_forecast_bias.ipynb) | Forecast bias by version | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/12_adaptive_forecast_bias.ipynb) |
| 13 | [Adaptive Planning: shared IT cost by headcount vs by real usage](adaptive-planning/13_adaptive_usage_allocation.ipynb) | Regression on cost drivers | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/13_adaptive_usage_allocation.ipynb) |
| 14 | [Adaptive Planning: catching fat-finger errors in budget submissions](adaptive-planning/14_adaptive_submission_errors.ipynb) | Robust z-score (median and MAD) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/14_adaptive_submission_errors.ipynb) |
| 15 | [Adaptive Planning workforce: how late will open roles really start](adaptive-planning/15_adaptive_tbh_slippage.ipynb) | Random Forest regressor | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/15_adaptive_tbh_slippage.ipynb) |
| 16 | [Adaptive Planning workforce: a range for personnel cost, not one number](adaptive-planning/16_adaptive_workforce_cost_range.ipynb) | Monte Carlo and tornado chart | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/16_adaptive_workforce_cost_range.ipynb) |
| 17 | [Adaptive Planning: backtracing a model you didn't build](adaptive-planning/17_adaptive_model_backtrace.ipynb) | Formula dependency graph (networkx) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/17_adaptive_model_backtrace.ipynb) |
| 18 | [Adaptive Planning: what a price increase really does to revenue](adaptive-planning/18_adaptive_price_elasticity.ipynb) | Log-log regression for price elasticity | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/18_adaptive_price_elasticity.ipynb) |
| 19 | [Workday Financials to Adaptive: reconciling the actuals load](adaptive-planning/19_workday_adaptive_actuals_recon.ipynb) | Reconciliation with break-cause tests | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/19_workday_adaptive_actuals_recon.ipynb) |
| 33 | [Spreading an annual budget into months](adaptive-planning/33_adaptive_budget_spread_shapes.ipynb) | K-Means on seasonal shapes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/adaptive-planning/33_adaptive_budget_spread_shapes.ipynb) |

### Workday Financials

Journals, accounts payable, spend categories and the actuals load from Workday Financials to Adaptive.

| # | Lab | Method | Run |
|---|---|---|---|
| 3 | [Workday Financials: unusual journal lines](workday-financials/03_workday_journal_anomalies.ipynb) | Isolation Forest | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/03_workday_journal_anomalies.ipynb) |
| 4 | [Workday Financials: duplicate supplier invoices that exact matching misses](workday-financials/04_workday_duplicate_invoices.ipynb) | Fuzzy text matching (difflib) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/04_workday_duplicate_invoices.ipynb) |
| 5 | [Workday Financials: which supplier invoices will be paid late](workday-financials/05_workday_ap_late_payment.ipynb) | Random Forest classifier | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/05_workday_ap_late_payment.ipynb) |
| 20 | [Workday Financials: suggesting spend category from the invoice line text](workday-financials/20_workday_spend_category.ipynb) | TF-IDF and logistic regression | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/20_workday_spend_category.ipynb) |

### FP&A, EPM and ERP (OneStream, Oracle EPM Cloud)

Intercompany, variance drivers, cash forecasting, renewals, capex and chart of accounts mapping.

| # | Lab | Method | Run |
|---|---|---|---|
| 6 | [OneStream: intercompany mismatches and their likely cause](fpa-epm-erp/06_onestream_intercompany.ipynb) | Tolerance rules, no ML | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/06_onestream_intercompany.ipynb) |
| 7 | [Oracle EPM Cloud: grouping cost centers by spend pattern](fpa-epm-erp/07_oracle_epm_costcenter_clusters.ipynb) | K-Means and PCA | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/07_oracle_epm_costcenter_clusters.ipynb) |
| 8 | [Oracle EPM Cloud: what explains budget vs actual variance](fpa-epm-erp/08_oracle_epm_variance_drivers.ipynb) | Decision tree | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/08_oracle_epm_variance_drivers.ipynb) |
| 31 | [Cash forecast: when will customers really pay](fpa-epm-erp/31_fpa_cash_collections_forecast.ipynb) | Gradient boosting on payment timing | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/31_fpa_cash_collections_forecast.ipynb) |
| 32 | [One forecast method does not fit every account](fpa-epm-erp/32_epm_forecast_method_tournament.ipynb) | Forecast method tournament | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/32_epm_forecast_method_tournament.ipynb) |
| 34 | [Early warning: which cost centers will overspend this year](fpa-epm-erp/34_fpa_overspend_early_warning.ipynb) | Random Forest classifier | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/34_fpa_overspend_early_warning.ipynb) |
| 35 | [Renewal revenue: one renewal rate hides where the risk is](fpa-epm-erp/35_fpa_renewal_arr_forecast.ipynb) | Logistic regression on renewals | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/35_fpa_renewal_arr_forecast.ipynb) |
| 39 | [ERP migration: mapping a legacy chart of accounts](fpa-epm-erp/39_erp_chart_of_accounts_mapping.ipynb) | TF-IDF text matching | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/39_erp_chart_of_accounts_mapping.ipynb) |
| 40 | [Capital projects: which ones will run over budget](fpa-epm-erp/40_epm_capex_overrun_prediction.ipynb) | Gradient boosting | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/40_epm_capex_overrun_prediction.ipynb) |

### Workforce planning

Sales capacity, support headcount, and spans and layers from the supervisory hierarchy.

| # | Lab | Method | Run |
|---|---|---|---|
| 36 | [Sales capacity planning: how much can the team really book](workforce-planning/36_workforce_sales_capacity.ipynb) | Capacity simulation | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/36_workforce_sales_capacity.ipynb) |
| 37 | [Support headcount: planning agents from ticket demand](workforce-planning/37_workforce_support_capacity.ipynb) | Demand-driven headcount model | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/37_workforce_support_capacity.ipynb) |
| 38 | [Org structure: spans and layers from the supervisory hierarchy](workforce-planning/38_workforce_spans_and_layers.ipynb) | Org hierarchy graph (networkx) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/38_workforce_spans_and_layers.ipynb) |

### AI in the Indian stock market

Nifty, sectors, volatility, portfolio risk and SIP outcomes. Education only, not investment advice.

| # | Lab | Method | Run |
|---|---|---|---|
| 9 | [Indian stock market: 50/200 day moving average crossover vs buy and hold](indian-markets/09_india_nifty_ma_crossover.ipynb) | 50/200 day moving average backtest | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/09_india_nifty_ma_crossover.ipynb) |
| 10 | [Indian stock market: how much can a 10 lakh sector portfolio lose in a bad day](indian-markets/10_india_portfolio_var.ipynb) | Monte Carlo VaR | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/10_india_portfolio_var.ipynb) |
| 21 | [Can a model predict if Nifty goes up tomorrow](indian-markets/21_india_direction_prediction.ipynb) | Random Forest, walk-forward test | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/21_india_direction_prediction.ipynb) |
| 22 | [Finding market regimes: calm, normal and stress](indian-markets/22_india_market_regimes.ipynb) | Gaussian mixture regimes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/22_india_market_regimes.ipynb) |
| 23 | [Forecasting volatility is easier than forecasting direction](indian-markets/23_india_volatility_forecast.ipynb) | Gradient boosting vs EWMA volatility | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/23_india_volatility_forecast.ipynb) |
| 24 | [Sector rotation: buying the sectors that are already winning](indian-markets/24_india_sector_momentum.ipynb) | Sector momentum backtest | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/24_india_sector_momentum.ipynb) |
| 25 | [Which stocks really move together](indian-markets/25_india_stock_clustering.ipynb) | Hierarchical clustering and PCA | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/25_india_stock_clustering.ipynb) |
| 26 | [Pairs trading: two stocks that always come back together](indian-markets/26_india_pairs_trading.ipynb) | Pairs trading with spread z-score | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/26_india_pairs_trading.ipynb) |
| 27 | [Reading market headlines: positive, negative or neutral](indian-markets/27_india_headline_sentiment.ipynb) | TF-IDF and logistic regression | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/27_india_headline_sentiment.ipynb) |
| 28 | [Spotting unusual price and volume days](indian-markets/28_india_unusual_volume.ipynb) | Isolation Forest | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/28_india_unusual_volume.ipynb) |
| 29 | [A 15-year SIP: what range of outcomes is realistic](indian-markets/29_india_sip_monte_carlo.ipynb) | Monte Carlo SIP outcomes | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/29_india_sip_monte_carlo.ipynb) |
| 30 | [Building a lower-risk portfolio with a cleaned-up covariance matrix](indian-markets/30_india_min_variance_portfolio.ipynb) | Minimum variance with Ledoit-Wolf covariance | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/30_india_min_variance_portfolio.ipynb) |

### India tax

GST input credit, TDS, advance tax and deferred tax. Worked examples, not tax advice.

| # | Lab | Method | Run |
|---|---|---|---|
| 41 | [GST input credit: matching the purchase register to GSTR-2B](tax-india/41_gst_itc_2b_matching.ipynb) | Cleaned invoice numbers, then a date and value fallback | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/41_gst_itc_2b_matching.ipynb) |
| 42 | [TDS on contractor bills: one bill at a time against a running total](tax-india/42_tds_contractor_threshold.ipynb) | Running totals per PAN | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/42_tds_contractor_threshold.ipynb) |
| 43 | [Advance tax: what a low forecast costs in interest](tax-india/43_advance_tax_forecast_error.ipynb) | Instalment rule and Monte Carlo | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/43_advance_tax_forecast_error.ipynb) |
| 44 | [Deferred tax: one machine, two depreciation schedules](tax-india/44_deferred_tax_depreciation.ipynb) | Book and tax depreciation schedules | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/44_deferred_tax_depreciation.ipynb) |

### Data engineering for finance

File formats, APIs, version control and lineage on ledger data.

| # | Lab | Method | Run |
|---|---|---|---|
| 45 | [A 3 million line ledger: CSV against Parquet, pandas against DuckDB](data-engineering/45_ledger_csv_parquet_duckdb.ipynb) | Parquet and DuckDB against pandas on CSV | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/45_ledger_csv_parquet_duckdb.ipynb) |
| 46 | [Reading invoices from an API while the ledger keeps moving](data-engineering/46_api_paging_offset_vs_keyset.ipynb) | Offset against keyset paging on a local API | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/46_api_paging_offset_vs_keyset.ipynb) |
| 47 | [Which change broke the revenue total? git bisect on a mapping file](data-engineering/47_git_bisect_mapping_file.ipynb) | git bisect with a check script | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/47_git_bisect_mapping_file.ipynb) |
| 48 | [Group P&L: tracing one number back to its ledger lines](data-engineering/48_consolidation_lineage.ipynb) | Line id kept through mapping, translation and elimination | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/48_consolidation_lineage.ipynb) |

## Topics covered

Workday Adaptive Planning, Workday Financials, Workday HCM to Adaptive personnel loads, OneStream intercompany, Oracle EPM Cloud, FP&A forecasting, budget vs actual variance, workforce planning, to-be-hired (TBH) slippage, cash collections forecasting, ARR and renewals, capex, chart of accounts mapping for ERP migration, anomaly detection, duplicate invoice detection, Random Forest, Isolation Forest, K-Means, decision trees, Monte Carlo simulation, Nifty, portfolio VaR, SIP, GST input credit and GSTR-2B matching, TDS on contractor bills, advance tax, deferred tax, Parquet, DuckDB, API paging, git bisect, data lineage in consolidation.

## Notes

- All data is synthetic. It is not real client data or real company data.
- The Indian market notebooks are for learning only. They are not investment advice or stock tips. I am not registered with SEBI.
- The India tax notebooks are worked examples for learning. They are not tax advice. Check the current rule before you rely on one.
- Vendor product names belong to their owners. This repo is not affiliated with Workday, OneStream or Oracle.

If a lab helps you, a star on the repo helps others find it.

## License

MIT. Copyright (c) 2026 Krishna Singh. You may use, change and share this code if you keep the copyright notice. See [LICENSE](LICENSE).
