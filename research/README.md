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

More studies are added every week.

## Datasets

All datasets are synthetic. Names, cost centers, accounts and amounts are invented. Each notebook rebuilds its dataset from a fixed seed, so the CSV here and the one the notebook writes are the same.

- **budget_errors_v1.csv**: 5,760 rows. Cost_Center, Account, Period, Prior, Budget, Label. 480 budget lines: 340 clean, 80 with one planted typing error (extra zero, missing zero, sign flipped, year in one month), 60 with a legitimate change (new project, cost cut, new account with no prior year, mid-year start). The label is the same on every month of a line.
- **journal_review_v1.csv**: 3,000 journal lines for one quarter. Journal_ID, Posted_Date, Account, Amount, Source, Created_By, Approved_By, Memo, Label. 40 lines labelled with one of six risk kinds, the rest Normal.
- **forecast_ranges_v1.csv**: 200 accounts x 60 months. Account, Kind, Month, Amount. Four kinds: Steady, Seasonal, Trend with shocks, Lumpy. Months 48 to 59 are the test year.
- **personnel_drift_hr_snapshots_v1.csv**: month-end HR snapshots for 12 months of a 600-person company. Worker_ID, Salary, FTE, Cost_Center, Active, Month.

## License

MIT, same as the rest of this repository. If you use a dataset, a link back to this folder is enough.
