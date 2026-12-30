
import time
import pandas as pd
from sqlalchemy import text

from src.db import engine
from src.providers.yahoo import fetch_daily_prices


def obtain_list_of_db_tickers(engine):
    """Retrieve security IDs and tickers from MySQL."""

    sql = text("""
        SELECT id, ticker
        FROM symbol
        WHERE is_active = 1
        ORDER BY id
    """)

    with engine.connect() as conn:
        return conn.execute(sql).fetchall()


def obtain_vendor_id(engine):
    """Retrieve the Yahoo Finance vendor ID."""

    sql = text("""
        SELECT id
        FROM data_vendor
        WHERE name = :name
    """)

    with engine.connect() as conn:
        return conn.execute(
            sql, {"name": "Yahoo Finance"}
        ).scalar_one()


def insert_daily_data_into_db(
    engine,
    data_vendor_id,
    symbol_id,
    daily_data
):
    """Insert historical prices into MySQL."""

    df = daily_data.copy()

    df["data_vendor_id"] = data_vendor_id
    df["symbol_id"] = symbol_id

    # Convert missing values into SQL NULL
    df = df.astype(object).where(
        pd.notna(df), None
    )

    records = df.to_dict(orient="records")

    sql = text("""
        INSERT INTO daily_price (
            data_vendor_id,
            symbol_id,
            price_date,
            open_price,
            high_price,
            low_price,
            close_price,
            adj_close_price,
            volume
        )
        VALUES (
            :data_vendor_id,
            :symbol_id,
            :price_date,
            :open_price,
            :high_price,
            :low_price,
            :close_price,
            :adj_close_price,
            :volume
        ) AS incoming
        ON DUPLICATE KEY UPDATE
            open_price = incoming.open_price,
            high_price = incoming.high_price,
            low_price = incoming.low_price,
            close_price = incoming.close_price,
            adj_close_price = incoming.adj_close_price,
            volume = incoming.volume
    """)

    with engine.begin() as conn:
        conn.execute(sql, records)

    return len(records)

if __name__ == "__main__":

    tickers = obtain_list_of_db_tickers(engine)

    print(f"Total securities selected: {len(tickers)}")
    vendor_id = obtain_vendor_id(engine)

    successful = 0
    failed = []
    total_records = 0

    for i, (symbol_id, ticker) in enumerate(tickers, start=1):

        print(f"[{i}/{len(tickers)}] Downloading {ticker}...")

        try:
            prices = fetch_daily_prices(
                ticker,
                start="2020-01-01",
                end="2026-01-01"
            )

            if prices.empty:
                raise ValueError("No price data returned.")

            count = insert_daily_data_into_db(
                engine,
                vendor_id,
                symbol_id,
                prices
            )

            total_records += count
            successful += 1

            print(f"{ticker}: {count} records processed.")

        except Exception as e:
            failed.append(ticker)
            print(f"FAILED {ticker}: {e}")

        time.sleep(1)

    engine.dispose()

    print("\n--- INGESTION SUMMARY ---")
    print(f"Successful securities: {successful}")
    print(f"Failed securities: {len(failed)}")
    print(f"Total records processed: {total_records}")
    print(f"Failed tickers: {failed}")