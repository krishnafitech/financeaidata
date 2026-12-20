# V01: Holt-Winters against three simple baselines

A rebuilt experiment. The original lab code was not saved, so this version was rebuilt from the written description. The synthetic data is different, so the numbers differ a little from the first write-up. The conclusion is the same.

- Holt-Winters is classical exponential smoothing with trend and season, a statistical method.
- Baselines: 12-month average, same month last year, last year plus 5%.
- Error metric: MAPE, the mean of the monthly absolute errors as a percentage of actuals, over the last 6 months.
- All data is synthetic.

Results from `python v01_forecast_backtest.py <step>`:

- test (one dataset): 12-month average 9.0%, same month last year 7.7%, last year + 5% 4.8%, Holt-Winters 3.0%
- seeds (20 datasets): Holt-Winters 3.3% on average, range 2.6% to 4.1%, lowest error in 20 of 20
- short: Holt-Winters 3.3% with 39 months of history, 3.7% with 24
- flat (no trend, no season): 12-month average 6.9%, Holt-Winters 7.9%; the average is lowest in 20 of 20

Files: `v01_forecast_backtest.py` (the experiment), `make_recording_files.py` (builds the workbook and diagrams), `v01_forecast_backtest.xlsx`, three PNG diagrams, `commands.txt`.
