CREATE DATABASE IF NOT EXISTS threats;
USE threats;

CREATE TABLE IF NOT EXISTS bad_ips (
    ip_address VARCHAR(45) PRIMARY KEY,
    country    CHAR(2),
    city       VARCHAR(100),
    latitude   DECIMAL(9,6),
    longitude  DECIMAL(9,6)
);