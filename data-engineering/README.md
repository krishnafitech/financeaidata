# Data engineering for finance: Python labs

File formats, APIs, version control and lineage on ledger data.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

## 45. A 3 million line ledger: CSV against Parquet, pandas against DuckDB

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/45_ledger_csv_parquet_duckdb.ipynb)

Method: Parquet and DuckDB against pandas on CSV.

![A 3 million line ledger: CSV against Parquet, pandas against DuckDB](images/45_ledger_csv_parquet_duckdb.png)

## 46. Reading invoices from an API while the ledger keeps moving

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/46_api_paging_offset_vs_keyset.ipynb)

Method: Offset against keyset paging on a local API.

![Reading invoices from an API while the ledger keeps moving](images/46_api_paging_offset_vs_keyset.png)

## 47. Which change broke the revenue total? git bisect on a mapping file

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/47_git_bisect_mapping_file.ipynb)

Method: git bisect with a check script.

![Which change broke the revenue total? git bisect on a mapping file](images/47_git_bisect_mapping_file.png)

## 48. Group P&L: tracing one number back to its ledger lines

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/data-engineering/48_consolidation_lineage.ipynb)

Method: Line id kept through mapping, translation and elimination.

![Group P&L: tracing one number back to its ledger lines](images/48_consolidation_lineage.png)
