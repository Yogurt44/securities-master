INSERT INTO exchange
    (abbrev, name, country, currency, timezone)
VALUES
    ('UNKNOWN', 'Unresolved US Exchange',
     'USA', 'USD', 'America/New_York')
ON DUPLICATE KEY UPDATE
    name = 'Unresolved US Exchange';

INSERT INTO data_vendor
    (name, website_url)
VALUES
    ('Yahoo Finance', 'https://finance.yahoo.com')
ON DUPLICATE KEY UPDATE
    website_url = 'https://finance.yahoo.com';