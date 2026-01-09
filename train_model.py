import warnings
import mysql.connector
import pandas as pd
from joblib import dump
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from config import DB_CONFIG

warnings.filterwarnings("ignore", category=UserWarning, module="pandas")


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM query_logs", conn)
    conn.close()
    return df


def train_and_save():
    df = load_data()
    print(f"Loaded {len(df)} records from query_logs")

    print(df.head())

    feature_cols = ["num_tables", "num_joins", "query_length", "estimated_rows"]
    X = df[feature_cols]
    y = df["execution_time"]

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42,
        min_samples_split=2,
        min_samples_leaf=1
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)

    print(f"\nMean Absolute Error (MAE): {mae:.3f} ms")
    print(f"R² Score: {r2:.4f}")

    dump(model, "query_cost_model.joblib")
    dump(feature_cols, "model_features.joblib")
    print("Model saved as query_cost_model.joblib")


if __name__ == "__main__":
    train_and_save()
