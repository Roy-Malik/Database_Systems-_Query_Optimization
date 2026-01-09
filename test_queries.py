test_queries = [
    # --- Simple Queries ---
    "SELECT * FROM customers;",
    "SELECT * FROM orders;",
    "SELECT * FROM customers WHERE city = 'Karachi';",
    "SELECT * FROM orders WHERE amount > 5000;",

    # --- Aggregation & Filtering ---
    "SELECT city, COUNT(*) FROM customers GROUP BY city;",
    "SELECT customer_id, AVG(amount) FROM orders GROUP BY customer_id;",
    "SELECT customer_id, SUM(amount) FROM orders WHERE amount > 1000 GROUP BY customer_id;",

    # --- Joins ---
    "SELECT c.name, o.amount FROM customers c JOIN orders o ON c.id = o.customer_id;",
    "SELECT c.city, SUM(o.amount) FROM customers c JOIN orders o ON c.id = o.customer_id GROUP BY c.city;",
    "SELECT c.name, COUNT(o.id) FROM customers c LEFT JOIN orders o ON c.id = o.customer_id GROUP BY c.name;",

    # --- Joins + Filters ---
    "SELECT c.name, o.amount FROM customers c JOIN orders o ON c.id = o.customer_id WHERE o.amount > 2000;",
    "SELECT c.city, AVG(o.amount) FROM customers c JOIN orders o ON c.id = o.customer_id WHERE o.amount BETWEEN 1000 AND 5000 GROUP BY c.city;",

    # --- Multi-level aggregation ---
    "SELECT city, COUNT(*) AS cnt FROM customers GROUP BY city HAVING COUNT(*) > 10;",
    "SELECT o.customer_id, SUM(o.amount) AS total_spent FROM orders o GROUP BY o.customer_id HAVING total_spent > 2000;",
    "SELECT c.city, MAX(o.amount) FROM customers c JOIN orders o ON c.id = o.customer_id GROUP BY c.city;"
]
