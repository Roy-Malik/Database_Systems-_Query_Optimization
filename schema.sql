CREATE DATABASE IF NOT EXISTS ml_query_optimizer;
USE ml_query_optimizer;

-- Demo tables
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    city VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS orders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    amount DECIMAL(10,2),
    order_date DATE,
    INDEX idx_customer (customer_id),
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

-- Table where we’ll log query features + execution time
CREATE TABLE IF NOT EXISTS query_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    query_text TEXT,
    num_tables INT,
    num_joins INT,
    query_length INT,
    estimated_rows INT,
    execution_time FLOAT
);

-- Sample data
INSERT INTO customers (name, city) VALUES
('Ali', 'Karachi'),
('Sara', 'Lahore'),
('Ahmed', 'Islamabad'),
('Fatima', 'Karachi'),
('Usman', 'Lahore');

INSERT INTO orders (customer_id, amount, order_date) VALUES
(1, 1200.50, '2024-01-01'),
(1, 500.00,  '2024-01-10'),
(2, 900.75,  '2024-02-05'),
(3, 1500.00, '2024-03-12'),
(4, 300.25,  '2024-03-20'),
(5, 2500.00, '2024-04-01'),
(2, 450.00,  '2024-04-15'),
(3, 700.00,  '2024-05-01'),
(4, 1300.00, '2024-05-05'),
(5, 1100.00, '2024-05-20');
