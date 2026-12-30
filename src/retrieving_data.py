
import pandas as pd
from sqlalchemy import text

from src.db import engine


def retrieve_daily_prices(
    ticker,
    start="2020-01-01",
    end="2026-01-01",
    vendor="Yahoo Finance"
):
    """Retrieve historical prices from the securities master."""

    sql = text("""
        SELECT
            dp.price_date,
            dp.open_price,
            dp.high_price,
            dp.low_price,
            dp.close_price,
            dp.adj_close_price,
            dp.volume
        FROM symbol AS s
        INNER JOIN daily_price AS dp
            ON dp.symbol_id = s.id
        INNER JOIN data_vendor AS dv
            ON dp.data_vendor_id = dv.id
        WHERE s.ticker = :ticker
            AND dv.name = :vendor
            AND dp.price_date >= :start
            AND dp.price_date < :end
        ORDER BY dp.price_date ASC
    """)

    with engine.connect() as conn:
        df = pd.read_sql_query(
            sql,
            conn,
            params={
                "ticker": ticker,
                "vendor": vendor,
                "start": start,
                "end": end
            },
            parse_dates=["price_date"],
            index_col="price_date"
        )

    return df


if __name__ == "__main__":

    prices = retrieve_daily_prices("AAPL")

    print("\nHistorical Apple prices:")
    print(prices.tail())

    print(f"\nTotal records: {len(prices)}")

    engine.dispose()
