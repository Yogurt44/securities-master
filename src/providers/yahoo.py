
import pandas as pd
import yfinance as yf


def fetch_daily_prices(
    ticker: str,
    start: str = "2000-01-01",
    end: str | None = None
) -> pd.DataFrame:

    # Convert symbols to Yahoo Finance format
    yahoo_ticker = ticker.replace(".", "-")

    # Download historical daily pricing data
    df = yf.Ticker(yahoo_ticker).history(
        start=start,
        end=end,
        interval="1d",
        auto_adjust=False
    )

    if df.empty:
        raise ValueError(f"No pricing data for {ticker}")

    # Convert the date index into a column
    df = df.reset_index()

    # Match our MySQL column names
    df = df.rename(columns={
        "Date": "price_date",
        "Open": "open_price",
        "High": "high_price",
        "Low": "low_price",
        "Close": "close_price",
        "Adj Close": "adj_close_price",
        "Volume": "volume"
    })

    df["price_date"] = pd.to_datetime(
        df["price_date"]
    ).dt.date

    columns = [
        "price_date",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "adj_close_price",
        "volume"
    ]

    return df[columns]


if __name__ == "__main__":
    prices = fetch_daily_prices(
        "AAPL",
        start="2020-01-01",
        end="2026-01-01"
    )

    print(prices.head())
    print(prices.tail())
    print(f"\nTotal price records: {len(prices)}")
