import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from data_loader import load_data
from indicators import add_indicators
from model import train_lstm

st.title("🚀 Pro Stock Analyzer")

stock = st.text_input("Enter Stock", "TCS.NS")
start = st.date_input("Start Date", pd.to_datetime("2023-01-01"))
end = st.date_input("End Date", pd.to_datetime("today"))

data = load_data(stock, start, end)

if not data.empty:
    data = add_indicators(data)

    st.subheader("📊 Data")
    st.write(data.tail())

    # Candlestick
    fig = go.Figure(data=[go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close']
    )])
    st.plotly_chart(fig)

    # Indicators
    st.line_chart(data[['Close', 'MA50']])
    st.line_chart(data[['MACD']])
    st.line_chart(data[['Upper', 'Lower']])

    # LSTM
    st.subheader("🤖 AI Prediction")
    pred = train_lstm(data)
    st.line_chart(pred)

else:
    st.error("No data found")
