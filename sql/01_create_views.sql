CREATE OR REPLACE VIEW user_sessions AS
SELECT *
FROM read_parquet('data/curated/analytics/user_sessions.parquet');

CREATE OR REPLACE VIEW funnel_events AS
SELECT *
FROM read_parquet('data/curated/analytics/funnel_events.parquet');

CREATE OR REPLACE VIEW user_demographics AS
SELECT *
FROM read_parquet('data/curated/analytics/user_demographics.parquet');

CREATE OR REPLACE VIEW orders_base AS
SELECT *
FROM read_parquet('data/curated/analytics/orders_base.parquet');
