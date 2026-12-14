import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, timedelta

import yfinance as yf
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class StockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Price Tracker")
        self.root.geometry("950x680")
        self.df = None
        self.canvas = None

        controls = ttk.Frame(root, padding=10)
        controls.pack(fill="x")

        today = datetime.now()
        year_ago = today - timedelta(days=365)

        ttk.Label(controls, text="Symbol:").grid(row=0, column=0, padx=5, sticky="w")
        self.symbol_var = tk.StringVar(value="NFLX")
        ttk.Entry(controls, textvariable=self.symbol_var, width=10).grid(row=0, column=1, padx=5)

        ttk.Label(controls, text="Start (YYYY-MM-DD):").grid(row=0, column=2, padx=5, sticky="w")
        self.start_var = tk.StringVar(value=year_ago.strftime("%Y-%m-%d"))
        ttk.Entry(controls, textvariable=self.start_var, width=12).grid(row=0, column=3, padx=5)

        ttk.Label(controls, text="End (YYYY-MM-DD):").grid(row=0, column=4, padx=5, sticky="w")
        self.end_var = tk.StringVar(value=today.strftime("%Y-%m-%d"))
        ttk.Entry(controls, textvariable=self.end_var, width=12).grid(row=0, column=5, padx=5)

        ttk.Button(controls, text="Fetch & Plot", command=self.fetch).grid(row=0, column=6, padx=10)
        self.save_btn = ttk.Button(controls, text="Save CSV", command=self.save_csv, state="disabled")
        self.save_btn.grid(row=0, column=7, padx=5)

        self.status = ttk.Label(root, text="Enter a symbol and dates, then click Fetch & Plot.")
        self.status.pack(fill="x", padx=10, pady=(0, 5))

        self.plot_frame = ttk.Frame(root)
        self.plot_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def fetch(self):
        symbol = self.symbol_var.get().strip().upper()
        if not symbol:
            messagebox.showerror("Input error", "Please enter a stock symbol.")
            return

        try:
            start = datetime.strptime(self.start_var.get().strip(), "%Y-%m-%d")
            end = datetime.strptime(self.end_var.get().strip(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Input error", "Dates must be in YYYY-MM-DD format.")
            return

        if start >= end:
            messagebox.showerror("Input error", "Start date must be before end date.")
            return

        self.status.config(text=f"Downloading {symbol}...")
        self.root.update_idletasks()

        try:
            raw = yf.download(symbol, start=start, end=end, progress=False, auto_adjust=False)
        except Exception as e:
            self.status.config(text="Download failed.")
            messagebox.showerror("Download error", str(e))
            return

        if raw is None or raw.empty:
            self.status.config(text="No data found.")
            messagebox.showerror("No data", f"No data found for {symbol} in that date range.")
            return

        # Newer yfinance versions return columns like ('Close', 'NFLX')
        if isinstance(raw.columns, pd.MultiIndex):
            raw.columns = raw.columns.get_level_values(0)

        df = raw[["Close"]].copy()
        df["MA7"] = df["Close"].rolling(window=7).mean()
        df.index.name = "Date"

        self.df = df
        self.symbol = symbol
        self.save_btn.config(state="normal")
        self.draw_chart()
        self.status.config(
            text=f"{symbol}: {len(df)} trading days, latest close {df['Close'].iloc[-1]:.2f}"
        )

    def draw_chart(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        fig = Figure(figsize=(9, 5), dpi=100)
        ax = fig.add_subplot(111)
        ax.plot(self.df.index, self.df["Close"], label="Close")
        ax.plot(self.df.index, self.df["MA7"], label="7-day MA")
        ax.set_title(f"{self.symbol} Stock Price")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price")
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.autofmt_xdate()
        fig.tight_layout()

        self.canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

    def save_csv(self):
        if self.df is None:
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            initialfile=f"{self.symbol}_prices.csv",
            filetypes=[("CSV files", "*.csv")],
        )
        if not path:
            return
        self.df.reset_index().to_csv(path, index=False)
        messagebox.showinfo("Saved", f"Data saved to:\n{path}")


if __name__ == "__main__":
    root = tk.Tk()
    app = StockApp(root)
    root.mainloop()