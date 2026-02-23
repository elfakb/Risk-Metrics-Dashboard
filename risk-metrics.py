import streamlit as st 
import numpy as np
import pandas as pd 
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime, timedelta


st.set_page_config(page_title = "Risk Metrics Dashboard", layout = "wide")

st.title("Risk Metrics Dashboard")


#Streamlit sidebar for user input

st.sidebar.header("Portfolio Settings")
tickers_input = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
tickers = st.sidebar.text_input(
    "Enter 5 tickers seperated by commas",
    ",".join(tickers_input))



tickers = [t.strip().upper() for t in tickers.split(",")]

weights_input = st.sidebar.text_input(
    "Enter weights for each ticker seperated by commas (must sum to 1)",
    "0.2, 0.2, 0.2, 0.2, 0.2"
)

weights = np.array([float(w.strip()) for w in weights_input.split(",")])

risk_free = st.sidebar.number_input("Risk-free rate", value=0.02)


start_date = datetime.today() - timedelta(365*2)
end_date = datetime.today()




data = yf.download(tickers , start = start_date, end = end_date)["Close"]

returns = np.log(data / data.shift(1)).dropna()

portfolio_returns = returns.dot(weights)


# risk metrics 

def sharpe_ratio(returns , rf):
    excess = returns - (rf/252)
    return np.sqrt(252) * excess.mean() / excess.std()


def sortino_ratio(returns , riskfactor):
    excess = returns - (riskfactor/252)
    downside = excess[excess < 0]
    downside_std = downside.std()
    sortino = np.sqrt(252) * excess.mean()/ downside_std
    return sortino


def var_historical(returns , alpha):
    var = np.percentile(returns , (1-alpha)*100)
    return var


sharpe = sharpe_ratio(portfolio_returns, risk_free)
sortino = sortino_ratio(portfolio_returns, risk_free)
var_95 = var_historical(portfolio_returns, 0.95)    
var_99 = var_historical(portfolio_returns, 0.99)


col1, col2, col3 , col4= st.columns(4)

col1.metric("Sharpe Ratio", round(sharpe,2))
col2.metric("Sortino Ratio", round(sortino,2))
col3.metric("VaR 95%" , round(var_95,4))
col4.metric("VaR 99%" , round(var_99,4))


cumulative = (1 + portfolio_returns).cumprod()

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=cumulative.index,
    y=cumulative,
    mode="lines",
    name="Portfolio Value"
))

fig.update_layout(
    title="Portfolio Cumulative Return",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)