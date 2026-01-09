import time

import mysql.connector

from config import DB_CONFIG

QUERIES = [
    # Light (simple table scans)
    "SELECT * FROM customers;",
    "SELECT * FROM orders;",
    "SELECT * FROM orders WHERE amount > 1000;",
    "SELECT * FROM orders WHERE order_date > '2024-03-01';",

    # Medium (filters + aggregates)
    "SELECT city, COUNT(*) FROM customers GROUP BY city;",
    "SELECT city, AVG(amount) FROM customers c "
    "JOIN orders o ON c.id = o.customer_id GROUP BY city;",
    "SELECT c.name, o.amount FROM customers c "
    "JOIN orders o ON c.id = o.customer_id WHERE o.amount BETWEEN 400 AND 2000;",

    # Heavy (joins, sorting, grouping)
    "SELECT c.city, SUM(o.amount) AS total_amount "
    "FROM customers c JOIN orders o ON c.id = o.customer_id "
    "GROUP BY c.city HAVING SUM(o.amount) > 1500 ORDER BY total_amount DESC;",
    "SELECT c.name, COUNT(o.id) AS num_orders "
    "FROM customers c LEFT JOIN orders o ON c.id = o.customer_id "
    "GROUP BY c.name HAVING COUNT(o.id) > 1 ORDER BY num_orders DESC;",
    "SELECT c.city, AVG(o.amount) AS avg_amt "
    "FROM customers c JOIN orders o ON c.id = o.customer_id "
    "WHERE o.order_date BETWEEN '2024-01-01' AND '2024-05-30' "
    "GROUP BY c.city ORDER BY avg_amt DESC;"
]


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def extract_features(query: str, rows_returned: int):
    """Extract numeric features that describe the query."""
    q = query.upper()
    num_joins = q.count(" JOIN ")
    num_tables = q.count(" FROM ") + num_joins
    num_conditions = q.count(" WHERE ")
    query_length = len(query)

    return num_tables, num_joins, num_conditions, query_length, rows_returned


def log_query(cursor, query: str):
    """Run query, measure time, extract features, insert into query_logs."""
    start = time.time()
    cursor.execute(query)
    results = cursor.fetchall()
    end = time.time()

    exec_time = (end - start) * 1000  # convert seconds → milliseconds
    rows_returned = len(results)

    num_tables, num_joins, num_conditions, query_length, est_rows = extract_features(query, rows_returned)

    cursor.execute("""
                   INSERT INTO query_logs
                   (query_text, num_tables, num_joins, query_length, estimated_rows, execution_time)
                   VALUES (%s, %s, %s, %s, %s, %s)
                   """, (query, num_tables, num_joins + num_conditions, query_length, est_rows, exec_time))


def main():
    conn = get_connection()
    cursor = conn.cursor()

    for round_num in range(5):
        print(f"\n--- Round {round_num + 1} ---")
        for q in QUERIES:
            print("Running:", q)
            log_query(cursor, q)
            conn.commit()
            time.sleep(0.1)

    cursor.close()
    conn.close()
    print("\nData collection complete! Check 'query_logs' in MySQL.")


if __name__ == "__main__":
    main()
