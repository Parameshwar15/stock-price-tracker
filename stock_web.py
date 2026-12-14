import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import date, timedelta

st.set_page_config(page_title="Stock Price Tracker", page_icon="📈", layout="wide")

st.title("📈 Stock Price Tracker")
st.caption("Enter a stock symbol and date range to view prices, moving average, and data.")


@st.cache_data(ttl=3600)
def load_data(symbol, start, end):
    df = yf.Ticker(symbol).history(start=start, end=end, auto_adjust=False)
    if df.empty:
        return df
    df = df[["Open", "High", "Low", "Close", "Volume"]].copy()
    df["MA7"] = df["Close"].rolling(window=7).mean()
    df.index = df.index.tz_localize(None)
    df.index.name = "Date"
    return df


# Sidebar inputs
with st.sidebar:
    st.header("Settings")
    symbol = st.text_input("Stock symbol", value="NFLX", help="Examples: AAPL, TCS.NS, ^NSEI").strip().upper()
    start_date = st.date_input("Start date", value=date.today() - timedelta(days=365))
    end_date = st.date_input("End date", value=date.today())
    run = st.button("Fetch data", type="primary", use_container_width=True)

if run or "symbol" not in st.session_state:
    if start_date >= end_date:
        st.error("Start date must be before end date.")
    elif not symbol:
        st.error("Please enter a stock symbol.")
    else:
        with st.spinner(f"Downloading {symbol}..."):
            try:
                df = load_data(symbol, str(start_date), str(end_date))
            except Exception as e:
                st.error(f"Download failed: {e}")
                df = None

        if df is not None and df.empty:
            st.warning(f"No data found for {symbol} in that date range.")
        elif df is not None:
            st.session_state["symbol"] = symbol
            st.session_state["df"] = df

df = st.session_state.get("df")
shown_symbol = st.session_state.get("symbol", "")

if df is not None and not df.empty:
    latest = df["Close"].iloc[-1]
    previous = df["Close"].iloc[-2] if len(df) > 1 else latest
    change = latest - previous
    change_pct = (change / previous) * 100 if previous else 0

    st.subheader(f"{shown_symbol}")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Latest close", f"{latest:,.2f}", f"{change:+,.2f} ({change_pct:+.2f}%)")
    c2.metric("Period high", f"{df['High'].max():,.2f}")
    c3.metric("Period low", f"{df['Low'].min():,.2f}")
    c4.metric("Avg volume", f"{df['Volume'].mean():,.0f}")

    tab_chart, tab_data = st.tabs(["📊 Chart", "🧾 Data table"])

    with tab_chart:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close", line=dict(width=2)))
        fig.add_trace(go.Scatter(x=df.index, y=df["MA7"], name="7-day MA", line=dict(dash="dash")))
        fig.update_layout(
            title=f"{shown_symbol} Closing Price",
            xaxis_title="Date",
            yaxis_title="Price",
            hovermode="x unified",
            height=500,
            legend=dict(orientation="h", y=1.05),
        )
        st.plotly_chart(fig, use_container_width=True)

    with tab_data:
        table = df.reset_index()
        table["Date"] = table["Date"].dt.strftime("%Y-%m-%d")
        st.dataframe(
            table.style.format({
                "Open": "{:,.2f}", "High": "{:,.2f}", "Low": "{:,.2f}",
                "Close": "{:,.2f}", "MA7": "{:,.2f}", "Volume": "{:,.0f}",
            }),
            use_container_width=True,
            height=450,
        )
        st.download_button(
            "⬇️ Download CSV",
            data=table.to_csv(index=False).encode("utf-8"),
            file_name=f"{shown_symbol}_prices.csv",
            mime="text/csv",
        )