# Risk Metrics Dashboard

### Portfolio Risk Analytics

An finance dashboard that analyzes a 5-asset portfolio using real market data and professional risk metrics.

This project simulates how portfolio risk is measured.

Built with:

* Python
* Streamlit
* NumPy & Pandas
* yFinance
* Plotly

---

## What This Dashboard Does

✔ Downloads 2 years of real historical price data
✔ Computes log returns
✔ Aggregates portfolio returns using custom weights
✔ Calculates advanced risk metrics
✔ Visualizes cumulative portfolio performance

All fully interactive.

---

## 1️⃣ Log Returns

Daily log return of an asset:

log_return_today = ln(price_t / price_{t-1})

Why log returns?

* Time additive
* More stable for modeling
* Standard in quantitative finance

---

## 2️⃣ Portfolio Return

portfolio_return = weights_vectorᵀ × asset_returns_vector

Explained form:

portfolio_return =
weight_1 × return_1

* weight_2 × return_2
* ...
* weight_n × return_n

---

## 3️⃣ Sharpe Ratio

Measures risk-adjusted return relative to total volatility.

Sharpe_Ratio =

√252 ×
(mean(portfolio_return − risk_free_rate_daily))
/ std(portfolio_return − risk_free_rate_daily)

---

## 4️⃣ Sortino Ratio


Sortino_Ratio =

√252 ×
mean(portfolio_return − risk_free_rate_daily)
/ std(downside_returns)

Where:

downside_returns = returns below 0

---

## 5️⃣ Historical Value at Risk (VaR)

Estimates worst expected loss at a given confidence level.

VaR_95 = 5th percentile of portfolio_return
VaR_99 = 1st percentile of portfolio_return

With 95% confidence, the daily loss should not exceed VaR_95.

---

# Dashboard Output

The app displays:

* Sharpe Ratio
* Sortino Ratio
* VaR (95%)
* VaR (99%)
* Cumulative Portfolio Performance Chart

The cumulative return is computed as:

cumulative_value = (1 + portfolio_return).cumprod()

---


(Add dashboard screenshot here)

Example:

![Dashboard](image.png)

---

# Demo Video



https://github.com/user-attachments/assets/1042aa83-7dd2-4e7a-bc7f-fe243bef9b39



https://github.com/user-attachments/assets/e2fda45e-3e79-4a80-8a35-71376257580b




