import warnings

import matplotlib.pyplot as plt
import mysql.connector
import numpy as np
import pandas as pd
import seaborn as sns
from joblib import load
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from config import DB_CONFIG

warnings.filterwarnings("ignore")


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def load_data():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM query_logs", conn)
    conn.close()
    return df


def evaluate_model():
    df = load_data()
    X = df[["num_tables", "num_joins", "query_length", "estimated_rows"]]
    y = df["execution_time"]

    model = load("query_cost_model.joblib")
    preds = model.predict(X)

    mae = mean_absolute_error(y, preds)
    mse = mean_squared_error(y, preds)
    rmse = np.sqrt(mse)
    mape = np.mean(np.abs((y - preds) / y)) * 100
    r2 = r2_score(y, preds)

    print("\nModel Performance Metrics:")
    print(f"Mean Absolute Error (MAE): {mae:.3f} ms")
    print(f"Mean Squared Error (MSE): {mse:.3f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.3f}")
    print(f"Mean Absolute Percentage Error (MAPE): {mape:.2f}%")
    print(f"R² Score: {r2:.4f}")

    plt.figure(figsize=(8, 6))
    plt.scatter(y, preds, alpha=0.6, edgecolors='k')
    plt.plot([y.min(), y.max()], [y.min(), y.max()], 'r--', lw=2)
    plt.xlabel("Actual Execution Time (ms)")
    plt.ylabel("Predicted Execution Time (ms)")
    plt.title("Actual vs Predicted Execution Time")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("model_performance_plot.png", dpi=300)
    plt.show()

    corr = df[["num_tables", "num_joins", "query_length", "estimated_rows", "execution_time"]].corr()
    plt.figure(figsize=(7, 5))
    sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Feature Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("correlation_heatmap.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    evaluate_model()
