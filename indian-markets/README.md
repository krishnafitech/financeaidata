# AI in the Indian stock market: Python and machine learning labs

Nifty, sectors, volatility, portfolio risk and SIP outcomes. Education only, not investment advice.

Each notebook runs in Google Colab with Runtime > Run all. No API keys, no logins, no uploads. Data is synthetic with a fixed seed.

These notebooks are for learning only. They are not investment advice or stock tips. I am not registered with SEBI. Data is synthetic or public index data.

## 9. Indian stock market: 50/200 day moving average crossover vs buy and hold

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/09_india_nifty_ma_crossover.ipynb)

![Indian stock market: 50/200 day moving average crossover vs buy and hold](images/09_india_nifty_ma_crossover.png)

## 10. Indian stock market: how much can a 10 lakh sector portfolio lose in a bad day

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/10_india_portfolio_var.ipynb)

![Indian stock market: how much can a 10 lakh sector portfolio lose in a bad day](images/10_india_portfolio_var.png)

## 21. Can a model predict if Nifty goes up tomorrow

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/21_india_direction_prediction.ipynb)

![Can a model predict if Nifty goes up tomorrow](images/21_india_direction_prediction.png)

## 22. Finding market regimes: calm, normal and stress

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/22_india_market_regimes.ipynb)

![Finding market regimes: calm, normal and stress](images/22_india_market_regimes.png)

## 23. Forecasting volatility is easier than forecasting direction

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/23_india_volatility_forecast.ipynb)

![Forecasting volatility is easier than forecasting direction](images/23_india_volatility_forecast.png)

## 24. Sector rotation: buying the sectors that are already winning

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/24_india_sector_momentum.ipynb)

![Sector rotation: buying the sectors that are already winning](images/24_india_sector_momentum.png)

## 25. Which stocks really move together

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/25_india_stock_clustering.ipynb)

![Which stocks really move together](images/25_india_stock_clustering.png)

## 26. Pairs trading: two stocks that always come back together

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/26_india_pairs_trading.ipynb)

Method: learn the hedge ratio by regression on the first 500 days. Then trade the next 750 days. Enter when the gap is more than 2 standard deviations wide, exit when it is back inside 0.5. Cost 0.1% per trade.

![Pairs trading: two stocks that always come back together](images/26_india_pairs_trading.png)

## 27. Reading market headlines: positive, negative or neutral

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/27_india_headline_sentiment.ipynb)

![Reading market headlines: positive, negative or neutral](images/27_india_headline_sentiment.png)

## 28. Spotting unusual price and volume days

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/28_india_unusual_volume.ipynb)

![Spotting unusual price and volume days](images/28_india_unusual_volume.png)

## 29. A 15-year SIP: what range of outcomes is realistic

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/29_india_sip_monte_carlo.ipynb)

Method: Monte Carlo with 5,000 possible futures. Each future is stitched from random 12-month blocks of the index history, so bad years and good years stay intact. I set the average index return to 12% a year, the same number the calculators use. So the only thing I test is the range around it.

![A 15-year SIP: what range of outcomes is realistic](images/29_india_sip_monte_carlo.png)

## 30. Building a lower-risk portfolio with a cleaned-up covariance matrix

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/krishnafitech/financeaidata/blob/main/indian-markets/30_india_min_variance_portfolio.ipynb)

![Building a lower-risk portfolio with a cleaned-up covariance matrix](images/30_india_min_variance_portfolio.png)

[Back to all labs](../README.md)
