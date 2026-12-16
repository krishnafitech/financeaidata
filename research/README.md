# Research series: benchmarks and datasets for finance systems

Each study takes one question from planning and finance systems work, publishes a labelled dataset, and compares methods on it with the same scoring. Every notebook runs in Google Colab with no keys, logins or uploads, and builds its data with a fixed seed, so the numbers match the write-up.

Write-ups: [financeaidata.com](https://financeaidata.com/)

## Studies

| # | Study | Dataset | Run |
|---|---|---|---|
| R01 | [Budget error detection: five methods on one labelled dataset](R01_budget_error_detection_benchmark.ipynb) | [budget_errors_v1.csv](datasets/budget_errors_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R01_budget_error_detection_benchmark.ipynb) |
| R02 | [Journal review: rules, anomaly score or both, with a fixed review budget](R02_journal_review_ranking_benchmark.ipynb) | [journal_review_v1.csv](datasets/journal_review_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R02_journal_review_ranking_benchmark.ipynb) |
| R03 | [Forecast ranges: does an 80% range really hold 80% of outcomes?](R03_forecast_range_calibration_benchmark.ipynb) | [forecast_ranges_v1.csv](datasets/forecast_ranges_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R03_forecast_range_calibration_benchmark.ipynb) |
| R04 | [Personnel plan drift: how fast does the plan move away from HR?](R04_personnel_plan_drift_simulation.ipynb) | [personnel_drift_hr_snapshots_v1.csv](datasets/personnel_drift_hr_snapshots_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R04_personnel_plan_drift_simulation.ipynb) |
| R05 | [Chart of accounts mapping: five matching methods on 600 legacy accounts](R05_chart_of_accounts_mapping_benchmark.ipynb) | [coa_mapping_v1.csv](datasets/coa_mapping_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R05_chart_of_accounts_mapping_benchmark.ipynb) |
| R06 | [Load reconciliation: finding the cause of each break, rules against a learned model](R06_load_reconciliation_break_causes.ipynb) | [recon_breaks_v1.csv](datasets/recon_breaks_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R06_load_reconciliation_break_causes.ipynb) |
| R07 | [Duplicate supplier invoices: four checks with planted duplicates and look-alikes](R07_duplicate_invoice_detection_benchmark.ipynb) | [duplicate_invoices_v1.csv](datasets/duplicate_invoices_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R07_duplicate_invoice_detection_benchmark.ipynb) |
| R08 | [A year of data quality checks: how often to run them, and what the reviewer sees first](R08_data_quality_check_cadence_simulation.ipynb) | [dq_issues_v1.csv](datasets/dq_issues_v1.csv) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/research/R08_data_quality_check_cadence_simulation.ipynb) |

More studies are added every week.

## Datasets

All datasets are synthetic. Names, cost centers, accounts and amounts are invented. Each notebook rebuilds its dataset from a fixed seed, so the CSV here and the one the notebook writes are the same.

- **budget_errors_v1.csv**: 5,760 rows. Cost_Center, Account, Period, Prior, Budget, Label. 480 budget lines: 340 clean, 80 with one planted typing error (extra zero, missing zero, sign flipped, year in one month), 60 with a legitimate change (new project, cost cut, new account with no prior year, mid-year start). The label is the same on every month of a line.
- **journal_review_v1.csv**: 3,000 journal lines for one quarter. Journal_ID, Posted_Date, Account, Amount, Source, Created_By, Approved_By, Memo, Label. 40 lines labelled with one of six risk kinds, the rest Normal.
- **forecast_ranges_v1.csv**: 200 accounts x 60 months. Account, Kind, Month, Amount. Four kinds: Steady, Seasonal, Trend with shocks, Lumpy. Months 48 to 59 are the test year.
- **personnel_drift_hr_snapshots_v1.csv**: month-end HR snapshots for 12 months of a 600-person company. Worker_ID, Salary, FTE, Cost_Center, Active, Month.

- **coa_mapping_v1.csv**: 600 legacy account names with Legacy_Code, Legacy_Name, Account_Type and the correct Target_Account in a 120-account chart. Names carry abbreviations, typos, codes and location suffixes.
- **recon_breaks_v1.csv**: 320 break lines between a mapped source and a loaded plan over three months: Period, Plan_Account, Cost_Center, Expected, Loaded, Diff, Cause, Entity. Seven causes.
- **duplicate_invoices_v1.csv**: 5,060 supplier invoices with 60 planted duplicates of six kinds (Duplicate_Of and Kind columns) and 40 suppliers that bill the same amount every month.
- **dq_issues_v1.csv**: 120 data quality issues over a year of daily loads: Kind, Start_Day, Daily_Amount, Blocked_Days.

## License

MIT, same as the rest of this repository. If you use a dataset, a link back to this folder is enough.
