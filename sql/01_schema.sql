
USE securities_master;

-- 1. Exchange reference data

CREATE TABLE IF NOT EXISTS exchange (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    abbrev VARCHAR(32) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    city VARCHAR(100),
    country VARCHAR(100),
    currency CHAR(3),
    timezone VARCHAR(64),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- 2. Financial data providers

CREATE TABLE IF NOT EXISTS data_vendor (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    website_url VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- 3. Financial instruments

CREATE TABLE IF NOT EXISTS symbol (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    exchange_id INT UNSIGNED NOT NULL,
    ticker VARCHAR(32) NOT NULL,
    instrument VARCHAR(64) NOT NULL,
    name VARCHAR(255),
    sector VARCHAR(100),
    currency CHAR(3),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    UNIQUE KEY uq_exchange_ticker (exchange_id, ticker),

    FOREIGN KEY (exchange_id)
        REFERENCES exchange(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;


-- 4. Historical daily market prices

CREATE TABLE IF NOT EXISTS daily_price (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    data_vendor_id INT UNSIGNED NOT NULL,
    symbol_id INT UNSIGNED NOT NULL,
    price_date DATE NOT NULL,

    open_price DECIMAL(19,6) NOT NULL,
    high_price DECIMAL(19,6) NOT NULL,
    low_price DECIMAL(19,6) NOT NULL,
    close_price DECIMAL(19,6) NOT NULL,
    adj_close_price DECIMAL(19,6),
    volume BIGINT UNSIGNED,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    UNIQUE KEY uq_daily_price (
        symbol_id, data_vendor_id, price_date
    ),

    INDEX idx_symbol_date (symbol_id, price_date),

    FOREIGN KEY (symbol_id)
        REFERENCES symbol(id),

    FOREIGN KEY (data_vendor_id)
        REFERENCES data_vendor(id),

    CHECK (high_price >= low_price),
    CHECK (high_price >= open_price),
    CHECK (high_price >= close_price),
    CHECK (low_price <= open_price),
    CHECK (low_price <= close_price),
    CHECK (low_price > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
