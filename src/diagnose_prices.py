
import yfinance as yf

FAILED_TICKERS = ["FDXF", "HONA", "HUBB", "VYLR"]

for ticker in FAILED_TICKERS:
    print(f"\n--- Investigating {ticker} ---")

    try:
        stock = yf.Ticker(ticker)

        history = stock.history(
            start="2020-01-01",
            end="2026-01-01",
            raise_errors=True
        )

        print(f"Requested period records: {len(history)}")

    except Exception as error:
        print(f"Historical request error: {error}")

    try:
        full_history = stock.history(
            period="max",
            raise_errors=True
        )

        if full_history.empty:
            print("No available price history.")
        else:
            print(f"First available date: {full_history.index.min()}")
            print(f"Last available date: {full_history.index.max()}")
            print(f"Total available records: {len(full_history)}")

    except Exception as error:
        print(f"Full history request error: {error}")
