# FP&A, EPM and ERP (OneStream, Oracle EPM Cloud): Python and machine learning labs

Intercompany, variance drivers, cash forecasting, renewals, capex and chart of accounts mapping.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 6. OneStream: intercompany mismatches and their likely cause

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/06_onestream_intercompany.ipynb)

Method: no ML on purpose. Simple tolerance plus root-cause rules. Not every problem needs a model, and this one shows that.

![OneStream: intercompany mismatches and their likely cause](images/06_onestream_intercompany.png)

## 7. Oracle EPM Cloud: grouping cost centers by spend pattern

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/07_oracle_epm_costcenter_clusters.ipynb)

![Oracle EPM Cloud: grouping cost centers by spend pattern](images/07_oracle_epm_costcenter_clusters.png)

## 8. Oracle EPM Cloud: what explains budget vs actual variance

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/08_oracle_epm_variance_drivers.ipynb)

![Oracle EPM Cloud: what explains budget vs actual variance](images/08_oracle_epm_variance_drivers.png)

## 31. Cash forecast: when will customers really pay

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/31_fpa_cash_collections_forecast.ipynb)

![Cash forecast: when will customers really pay](images/31_fpa_cash_collections_forecast.png)

## 32. One forecast method does not fit every account

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/32_epm_forecast_method_tournament.ipynb)

Method: a small tournament. Five simple forecast methods run on every account. For each account I pick the method that did best on an earlier 12 months, then test that pick on the final 12 months it has not seen.

![One forecast method does not fit every account](images/32_epm_forecast_method_tournament.png)

## 34. Early warning: which cost centers will overspend this year

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/34_fpa_overspend_early_warning.ipynb)

![Early warning: which cost centers will overspend this year](images/34_fpa_overspend_early_warning.png)

## 35. Renewal revenue: one renewal rate hides where the risk is

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/35_fpa_renewal_arr_forecast.ipynb)

![Renewal revenue: one renewal rate hides where the risk is](images/35_fpa_renewal_arr_forecast.png)

## 39. ERP migration: mapping a legacy chart of accounts

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/39_erp_chart_of_accounts_mapping.ipynb)

Method: three matchers. Shared whole words. TF-IDF on pieces of words. And TF-IDF after replacing the legacy short forms and old terms that the analyst already knows (about half of them). Each legacy account gets its best target and a confidence score, so confident matches go through and the rest go to a person.

![ERP migration: mapping a legacy chart of accounts](images/39_erp_chart_of_accounts_mapping.png)

## 40. Capital projects: which ones will run over budget

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/fpa-epm-erp/40_epm_capex_overrun_prediction.ipynb)

![Capital projects: which ones will run over budget](images/40_epm_capex_overrun_prediction.png)

[Back to all labs](../README.md)
