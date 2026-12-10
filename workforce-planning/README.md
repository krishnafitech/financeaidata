# Workforce planning: Python and machine learning labs

Sales capacity, support headcount, and spans and layers from the supervisory hierarchy.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 36. Sales capacity planning: how much can the team really book

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/36_workforce_sales_capacity.ipynb)

Method: Monte Carlo, 3,000 runs of the year with hiring delays, a ramp-up period, rep attrition with a backfill gap, and real attainment below 100%. Then one input is moved at a time to see which one matters most.

![Sales capacity planning: how much can the team really book](images/36_workforce_sales_capacity.png)

## 37. Support headcount: planning agents from ticket demand

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/37_workforce_support_capacity.ipynb)

![Support headcount: planning agents from ticket demand](images/37_workforce_support_capacity.png)

## 38. Org structure: spans and layers from the supervisory hierarchy

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/workforce-planning/38_workforce_spans_and_layers.ipynb)

Method: build the reporting tree as a graph with networkx (pre-installed in Colab), then measure layer and span of control for every manager. No ML here. It is a structure check.

![Org structure: spans and layers from the supervisory hierarchy](images/38_workforce_spans_and_layers.png)

[Back to all labs](../README.md)
