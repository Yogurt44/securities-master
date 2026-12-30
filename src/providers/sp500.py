
from io import StringIO

import pandas as pd
import requests


SP500_URL = (
    "https://en.wikipedia.org/wiki/"
    "List_of_S%26P_500_companies"
)


def fetch_sp500() -> pd.DataFrame:
    """Retrieve and normalize current S&P 500 constituents."""

    response = requests.get(
        SP500_URL,
        headers={
            "User-Agent": "SecuritiesMaster/0.1 (educational project)"
        },
        timeout=30,
    )

    response.raise_for_status()

    tables = pd.read_html(StringIO(response.text))

    df = next(
        table for table in tables
        if {"Symbol", "Security", "GICS Sector"}.issubset(
            table.columns
        )
    )

    df = df.rename(columns={
        "Symbol": "ticker",
        "Security": "name",
        "GICS Sector": "sector",
        "GICS Sub-Industry": "industry",
        "CIK": "cik",
    })

    df = df[
        ["ticker", "name", "sector", "industry", "cik"]
    ].copy()

    df["ticker"] = df["ticker"].str.strip()
    df["name"] = df["name"].str.strip()

    df["cik"] = df["cik"].astype(str).str.zfill(10)

    df = df.drop_duplicates(subset=["ticker"])

    if df.empty:
        raise ValueError("No securities retrieved.")

    return df


if __name__ == "__main__":
    securities = fetch_sp500()

    print(securities.head().to_string(index=False))
    print(f"\nTotal securities: {len(securities)}")
