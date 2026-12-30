
from sqlalchemy import text

from src.db import engine
from src.providers.sp500 import fetch_sp500


def ingest_symbols():
    df = fetch_sp500()

    with engine.begin() as connection:

        exchange_id = connection.execute(
            text("""
                SELECT id
                FROM exchange
                WHERE abbrev = 'UNKNOWN'
            """)
        ).scalar_one()

        records = []

        for row in df.itertuples(index=False):
            records.append({
                "exchange_id": exchange_id,
                "ticker": row.ticker,
                "instrument": "stock",
                "name": row.name,
                "sector": row.sector,
                "currency": "USD"
            })

        query = text("""
            INSERT INTO symbol (
                exchange_id,
                ticker,
                instrument,
                name,
                sector,
                currency
            )
            VALUES (
                :exchange_id,
                :ticker,
                :instrument,
                :name,
                :sector,
                :currency
            ) AS incoming
            ON DUPLICATE KEY UPDATE
                name = incoming.name,
                sector = incoming.sector
        """)

        connection.execute(query, records)

    print(f"Successfully processed {len(records)} securities.")


if __name__ == "__main__":
    ingest_symbols()
