import random

import mysql.connector

from config import DB_CONFIG


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def generate_random_query_data(n=250):
    """Generate synthetic query log entries with varied features."""
    queries = []
    for i in range(n):
        num_tables = random.randint(1, 3)
        num_joins = max(0, num_tables - 1)
        num_conditions = random.randint(0, 3)
        query_length = random.randint(40, 220)
        estimated_rows = random.randint(10, 2000)

        # Simulation of execution time (ms)
        base_time = 1.5 * num_tables + 0.8 * num_joins + 0.3 * num_conditions
        noise = random.uniform(0.5, 5.0)
        exec_time = (base_time + (estimated_rows / 800)) * noise

        # Fake query text for realism
        query_text = f"SELECT * FROM table_{random.randint(1, 5)} WHERE conds={num_conditions};"
        queries.append((query_text, num_tables, num_joins, query_length, estimated_rows, exec_time))
    return queries


def main():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM query_logs;")
    dataset = generate_random_query_data(250)

    insert_sql = """
                 INSERT INTO query_logs
                 (query_text, num_tables, num_joins, query_length, estimated_rows, execution_time)
                 VALUES (%s, %s, %s, %s, %s, %s) \
                 """
    cursor.executemany(insert_sql, dataset)
    conn.commit()

    print(f"Inserted {len(dataset)} synthetic query logs into MySQL.")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()
