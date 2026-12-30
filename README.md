
# Securities Master

A financial data engineering system for collecting,
storing, validating, and retrieving historical equity
market data using Python and MySQL.

The project implements a relational securities master
and historical market data pipeline designed to support
financial analytics and quantitative research.

## Features

- S&P 500 security reference data ingestion
- Historical OHLCV market data ingestion
- Relational database schema
- Modular data provider architecture
- Idempotent database upserts
- Transaction management
- Database integrity constraints
- Exception handling
- SQL-based data quality validation
- Historical data retrieval using pandas

## V1 Results

- 503 securities attempted
- 499 securities successfully processed
- 740,974 historical price records processed
- 99.2% security ingestion success rate
- Historical period: January 2020 to December 2025
- Zero invalid stored records detected by the
  implemented data quality query

## Technology Stack

- Python
- MySQL
- SQLAlchemy
- PyMySQL
- pandas
- yfinance
- Git

## Architecture

```mermaid
flowchart TD
    A[S&P 500 Reference Data] --> B[Symbol Ingestion]
    C[Yahoo Finance] --> D[Price Ingestion]
    B --> E[(MySQL Securities Master)]
    D --> E
    E --> F[Data Quality Validation]
    E --> G[Python Data Retrieval]
    G --> H[Financial Analytics and Quant Research]
```

## Project Structure

- src/ - Python ingestion and retrieval modules
- src/providers/ - External data provider modules
- sql/ - Database schema and reference data
- tests/ - Reserved for automated tests
- requirements.txt - Python dependencies

## Execution

Configure the MySQL database and local environment
variables before running the following modules.

```bash
pip install -r requirements.txt

python -m src.ingest_symbols
python -m src.ingest_prices
python -m src.retrieving_data
```

## Known Limitations

- Current constituent selection introduces survivorship bias.
- FDXF, HONA and VYLR returned no pricing data for
  the requested historical period.
- HUBB ingestion failed due to a database check constraint.
- Historical ingestion is sequential.
- Yahoo Finance is used as the initial data provider.
- Automated scheduling and testing are not yet implemented.

## Future Development

- Incremental data ingestion
- Automated data quality testing
- Concurrent data downloads
- Structured logging and retry mechanisms
- Pipeline orchestration
- Additional financial data providers
- Quantitative research integration

## Version

V1.0.0 - Historical financial data infrastructure
