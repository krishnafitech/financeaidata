# India tax: Python labs

GST input credit, TDS, advance tax and deferred tax. Worked examples, not tax advice.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 41. GST input credit: matching the purchase register to GSTR-2B

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/41_gst_itc_2b_matching.ipynb)

Method: Cleaned invoice numbers, then a date and value fallback.

![GST input credit: matching the purchase register to GSTR-2B](images/41_gst_itc_2b_matching.png)

## 42. TDS on contractor bills: one bill at a time against a running total

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/42_tds_contractor_threshold.ipynb)

Method: Running totals per PAN.

![TDS on contractor bills: one bill at a time against a running total](images/42_tds_contractor_threshold.png)

## 43. Advance tax: what a low forecast costs in interest

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/43_advance_tax_forecast_error.ipynb)

Method: Instalment rule and Monte Carlo.

![Advance tax: what a low forecast costs in interest](images/43_advance_tax_forecast_error.png)

## 44. Deferred tax: one machine, two depreciation schedules

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/tax-india/44_deferred_tax_depreciation.ipynb)

Method: Book and tax depreciation schedules.

![Deferred tax: one machine, two depreciation schedules](images/44_deferred_tax_depreciation.png)
