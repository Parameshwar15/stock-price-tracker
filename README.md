# Stock Price Tracker

A Python project for tracking stock prices, calculating a 7-day moving average, and viewing the results as a chart and data table. It works as a **desktop app**, a **web app** you can open in any browser, and a **command-line script**.

**Live web app:** https://stock-price-tracker-15.streamlit.app

## Features

- Look up US stocks, Indian stocks (NSE and BSE), and market indices such as Nifty 50 and Sensex
- Choose any start and end date
- View the closing price and 7-day moving average on an interactive chart
- See summary figures: latest close, daily change, period high and low, and average volume
- Browse the full price table (Open, High, Low, Close, Volume, MA7)
- Download the data as a CSV file
- Run as a desktop window, a web app, or a command-line script

## Project Structure

```
StockPriceTracker/
├── stock_web.py          # Streamlit web app (shareable online)
├── stock_app.py          # Tkinter desktop app
├── StockPriceTracker.py  # Original command-line script
├── requirements.txt      # Python dependencies
├── NFLX_stock_plot.png   # Sample chart
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- Internet connection (data comes from Yahoo Finance through yfinance)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/paramesbwar15/stock-price-tracker.git
   cd stock-price-tracker
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

### Running the Apps

**Web app (browser)**

```bash
python -m streamlit run stock_web.py
```

Your browser opens at `http://localhost:8501`. Press `Ctrl + C` in the terminal to stop it.

**Desktop app (window)**

```bash
python stock_app.py
```

**Command-line script**

```bash
python StockPriceTracker.py
```

This fetches 30 days of data for the ticker set in the script, saves it to a CSV file, and saves a chart as a PNG.

## How to Use

1. Enter a stock symbol, such as `AAPL`, or an Indian stock with the exchange suffix, such as `TCS.NS`.
2. Choose a start and end date.
3. Click **Fetch data** (web) or **Fetch & Plot** (desktop).
4. Review the summary figures, the chart, and the data table.
5. Click **Download CSV** or **Save CSV** to keep the data.

### Symbol Examples

| Market | Format | Examples |
|---|---|---|
| US stocks | Ticker only | `AAPL`, `MSFT`, `NFLX`, `NVDA` |
| Indian stocks (NSE) | Add `.NS` | `RELIANCE.NS`, `TCS.NS`, `INFY.NS`, `HDFCBANK.NS` |
| Indian stocks (BSE) | Add `.BO` | `RELIANCE.BO` |
| Indices | Use the index code | `^NSEI` (Nifty 50), `^BSESN` (Sensex) |

Indian stock prices are shown in rupees (₹).

## Deploying Your Own Copy

The web app can be hosted for free on Streamlit Community Cloud:

1. Push this project to a public GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub, and click **Create app**.
3. Select the repository and set the main file to `stock_web.py`.
4. Click **Deploy**.

Free apps may sleep after a period of no use. The first visit after that can take about 30 seconds to wake up.

## Technologies Used

- **Python** for all application logic
- **yfinance** to fetch historical market data
- **Pandas** for data cleaning, calculations, and CSV export
- **Streamlit** for the browser-based interface
- **Plotly** for interactive charts
- **Tkinter** for the desktop interface
- **Matplotlib** for static chart images
- **Git and GitHub** for version control and deployment

## What I Learned

- Working with live financial data and handling missing or unexpected responses
- Calculating moving averages and daily price changes with Pandas
- Building an interactive dashboard with Streamlit and caching slow data requests
- Creating a desktop GUI with Tkinter
- Managing Python environments and resolving package installation errors on Windows
- Publishing a web app and sharing it through a public link

## Notes and Limitations

- Market data from Yahoo Finance may be delayed and is for analysis, not for live trading decisions.
- Some older library versions do not install on newer Python releases. If installation fails, remove the version numbers from `requirements.txt` so the latest compatible versions are installed.

## Future Improvements

- Compare multiple tickers on one chart
- Add more indicators such as RSI and MACD
- Send alerts when a price crosses a set threshold
- Store historical data in a database

## License

This project is licensed under the GPL-3.0 License. See the `LICENSE` file for details.

## Author

**S.Parameshwar** | [GitHub](https://github.com/paramesbwar15)
