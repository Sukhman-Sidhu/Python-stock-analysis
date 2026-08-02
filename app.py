import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# GOOGLE STOCK MARKET ANALYSIS
# ==========================================

print("=" * 60)
print("        GOOGLE STOCK MARKET ANALYSIS")
print("=" * 60)

try:
    # ---------------------------------
    # DOWNLOAD GOOGLE STOCK DATA
    # ---------------------------------

    print("\nDownloading Google Stock Data...\n")

    stock = yf.download(
        "GOOGL",
        start="2022-01-01",
        end="2026-01-01",
        auto_adjust=False,
        progress=False
    )

    # ---------------------------------
    # FIX MULTIINDEX COLUMNS
    # ---------------------------------

    if isinstance(stock.columns, pd.MultiIndex):
        stock.columns = stock.columns.get_level_values(0)

    # Check if data is downloaded
    if stock.empty:
        raise Exception("No data downloaded!")

    print("✓ Stock Data Downloaded Successfully!")

    # ---------------------------------
    # DISPLAY DATA
    # ---------------------------------

    print("\nFirst 10 Records\n")
    print(stock.head(10))

    print("\nLast 10 Records\n")
    print(stock.tail(10))

    # ---------------------------------
    # DATASET INFORMATION
    # ---------------------------------

    print("\nDataset Information")
    print("-" * 50)
    stock.info()

    print("\nStatistical Summary")
    print("-" * 50)
    print(stock.describe())

    # ---------------------------------
    # DAILY RETURN
    # ---------------------------------

    stock["Daily Return"] = stock["Close"].pct_change()

    # ---------------------------------
    # MOVING AVERAGES
    # ---------------------------------

    stock["20 Day MA"] = stock["Close"].rolling(window=20).mean()
    stock["50 Day MA"] = stock["Close"].rolling(window=50).mean()

    # ---------------------------------
    # PRICE ANALYSIS
    # ---------------------------------

    highest_price = stock["Close"].max()
    lowest_price = stock["Close"].min()
    average_price = stock["Close"].mean()
    total_volume = stock["Volume"].sum()

    print("\n" + "=" * 60)
    print("STOCK ANALYSIS")
    print("=" * 60)

    print(f"Highest Closing Price : ${highest_price:.2f}")
    print(f"Lowest Closing Price  : ${lowest_price:.2f}")
    print(f"Average Closing Price : ${average_price:.2f}")
    print(f"Total Trading Volume  : {int(total_volume):,}")

    # ---------------------------------
    # GRAPH 1 : CLOSING PRICE
    # ---------------------------------

    plt.figure(figsize=(12, 6))

    plt.plot(stock.index,
             stock["Close"].values,
             color="blue",
             linewidth=2)

    plt.title("Google Closing Stock Price")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # ---------------------------------
    # GRAPH 2 : TRADING VOLUME
    # ---------------------------------

    plt.figure(figsize=(12, 6))

    plt.bar(stock.index,
            stock["Volume"].values)

    plt.title("Google Trading Volume")
    plt.xlabel("Date")
    plt.ylabel("Volume")

    plt.tight_layout()
    plt.show()

    # ---------------------------------
    # GRAPH 3 : MOVING AVERAGES
    # ---------------------------------

    plt.figure(figsize=(14, 7))

    plt.plot(stock.index,
             stock["Close"].values,
             label="Closing Price")

    plt.plot(stock.index,
             stock["20 Day MA"].values,
             label="20-Day Moving Average")

    plt.plot(stock.index,
             stock["50 Day MA"].values,
             label="50-Day Moving Average")

    plt.title("Google Stock Price with Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

    # ---------------------------------
    # BEST & WORST RETURN
    # ---------------------------------

    best_day = stock["Daily Return"].idxmax()
    worst_day = stock["Daily Return"].idxmin()

    print("\n" + "=" * 60)

    print(f"Best Return Day  : {best_day.date()}")
    print(f"Return           : {stock.loc[best_day, 'Daily Return']:.4f}")

    print()

    print(f"Worst Return Day : {worst_day.date()}")
    print(f"Return           : {stock.loc[worst_day, 'Daily Return']:.4f}")

    print("\n" + "=" * 60)
    print("PROJECT COMPLETED SUCCESSFULLY")
    print("=" * 60)

# ---------------------------------
# ERROR HANDLING
# ---------------------------------

except Exception as e:
    print("\nERROR OCCURRED")
    print(e)