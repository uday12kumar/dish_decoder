CREATE USER IF NOT EXISTS uguntu WITH PASSWORD 'uguntu_password';
ALTER ROLE uguntu SET client_encoding TO 'utf8';
ALTER ROLE uguntu SET default_transaction_isolation TO 'read committed';
ALTER ROLE uguntu SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE dish_decoder TO uguntu;