CREATE DATABASE customer_recommendation;

USE customer_recommendation;

CREATE TABLE online_retail (
    Invoice VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate DATETIME,
    Price DECIMAL(10,2),
    CustomerID BIGINT,
    Country VARCHAR(100),
    TotalPrice DECIMAL(10,2)
);