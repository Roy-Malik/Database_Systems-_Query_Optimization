import warnings

import mysql.connector
import numpy as np
from joblib import load

from config import DB_CONFIG

warnings.filterwarnings("ignore")


def get_connection():
    """Connect to MySQL using a config file."""
    return mysql.connector.connect(**DB_CONFIG)


def extract_features(query: str, est_rows: int):
    """Extract numeric features from query text."""
    q = query.upper()
    num_joins = q.count(" JOIN ")
    num_tables = q.count(" FROM ") + num_joins
    query_length = len(query)
    return [num_tables, num_joins, query_length, est_rows]


def estimate_rows(query: str):
    """
    Use MySQL EXPLAIN to estimate rows scanned by the query.
    Returns 0 if EXPLAIN fails (syntax or permissions).
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("EXPLAIN " + query)
        result = cursor.fetchall()
        if not result:
            return 0
        total_rows = sum(r.get("rows", 0) for r in result if "rows" in r)
        return int(total_rows)
    except Exception as e:
        print(" 💔 EXPLAIN failed, using est_rows=0 →", e)
        return 0
    finally:
        cursor.close()
        conn.close()


def generate_query_variants(base_query: str):
    """
    Generate alternative SQL variants for the optimizer to test.
    """
    variants = [base_query]

    # Example variants
    if "JOIN" in base_query.upper():
        variants.append(base_query.replace("JOIN", "INNER JOIN"))
        variants.append(base_query.replace("JOIN", "LEFT JOIN"))
    if "WHERE" in base_query.upper():
        variants.append(base_query + " ORDER BY RAND() LIMIT 100")
    if "SELECT *" in base_query.upper():
        variants.append(base_query.replace("SELECT *", "SELECT COUNT(*)"))

    return list(set(variants))


def evaluate_variants(model, features, variants):
    results = []
    for q in variants:
        est_rows = estimate_rows(q)
        feats = extract_features(q, est_rows)
        cost = model.predict(np.array([feats]))[0]
        results.append((q, cost))
    return sorted(results, key=lambda x: x[1])  # cheapest first


def main():
    print("ML Query Cost Estimator")
    print("Type any SQL SELECT query and I'll predict its execution time (in ms).")
    print("Type 'exit' to quit.\n")

    # Load model + feature order
    model = load("query_cost_model.joblib")
    features = load("model_features.joblib")

    while True:
        query = input("Enter SQL query: ").strip()
        if query.lower() == "exit":
            print("Exiting... ")
            break

        if not query.lower().startswith("select"):
            print(" X Only SELECT queries supported for prediction.\n")
            continue

        est_rows = estimate_rows(query)
        feature_values = extract_features(query, est_rows)
        predicted_time = model.predict(np.array([feature_values]))[0]

        print("\n--- Prediction Result ---")
        print(f"Feature order: {features}")
        print(f"Feature values: {feature_values}")
        print(f"Predicted Execution Time: {predicted_time:.3f} ms\n")


if __name__ == "__main__":
    main()
