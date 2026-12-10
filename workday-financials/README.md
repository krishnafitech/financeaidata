# Workday Financials: Python and machine learning labs

Journals, accounts payable, spend categories and the actuals load from Workday Financials to Adaptive.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 3. Workday Financials: unusual journal lines

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/03_workday_journal_anomalies.ipynb)

![Workday Financials: unusual journal lines](images/03_workday_journal_anomalies.png)

## 4. Workday Financials: duplicate supplier invoices that exact matching misses

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/04_workday_duplicate_invoices.ipynb)

Method: exact match vs fuzzy match (text similarity from Python's built-in difflib, amount within 1%, date within 10 days).

![Workday Financials: duplicate supplier invoices that exact matching misses](images/04_workday_duplicate_invoices.png)

## 5. Workday Financials: which supplier invoices will be paid late

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/05_workday_ap_late_payment.ipynb)

![Workday Financials: which supplier invoices will be paid late](images/05_workday_ap_late_payment.png)

## 20. Workday Financials: suggesting spend category from the invoice line text

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workday-financials/20_workday_spend_category.ipynb)

![Workday Financials: suggesting spend category from the invoice line text](images/20_workday_spend_category.png)

[Back to all labs](../README.md)
