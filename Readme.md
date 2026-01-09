# Machine Learning–Based Query Optimizer

**Course Project:** Database Systems / Machine Learning Integration
**Developer:** Muhammad Ammar Shahid
**Language:** Python 3.x
**Database:** MySQL
**Frameworks:** scikit-learn, pandas, matplotlib


##  Overview

This project implements a **Machine--Learning-powered Query Optimizer** that predicts SQL query execution costs and recommends the most efficient query variant.
Traditional query optimizers rely on static heuristics and rule-based estimations.
This system instead **learns from past query logs** and **uses ML models (Random Forest Regressor)** to estimate and minimize execution time dynamically.

The optimizer can:

* Analyze the structure of SQL queries
* Predict their execution cost (in milliseconds)
* Generate and evaluate query variants
* Recommend the lowest-cost alternative automatically


##  Project Workflow

1. **Data Collection**

   * `collect_data.py` logs queries executed on MySQL and records runtime.
   * Each log includes: number of tables, joins, query length, row estimates, and actual execution time.

2. **Synthetic Data Generation**

   * `generate_dataset.py` creates a larger synthetic dataset (2000+ rows) simulating real query costs.
   * The generated file `query_logs_big.csv` feeds into model training.

3. **Model Training**

   * `train_model.py` trains a **Random Forest Regressor** on historical query data.
   * The model learns patterns between query structure and cost.
   * Output:

     * `query_cost_model.joblib` → trained ML model
     * `model_features.joblib` → feature order for future predictions

4. **Performance Visualization**

   * `visualize_results.py` plots **actual vs predicted** query costs, showing model accuracy (R² ≈ 0.9140).
   * Output: `model_performance_plot.png`

5. **Prediction Module**

   * `predict_cost.py` allows real-time prediction of query cost.
   * The script uses MySQL’s `EXPLAIN` command to estimate rows and then predicts runtime via the model.

6. **Optimization Engine**

   * `optimizer.py` acts as the **core ML optimizer**.
   * It generates multiple valid variants of a given SQL query (JOIN types, filters, ORDERs, etc.).
   * Each variant’s cost is predicted, ranked, and the **lowest-cost query** is returned.

7. **Testing Suite**

   * `test_queries.py` contains 15–50 benchmark queries to test optimization logic.


##  Project Structure

```
ml_query_optimizer/
│
├── config.py                # MySQL connection settings
├── train_model.py           # Train ML model on query logs
├── predict_cost.py          # Predict cost of SQL queries
├── optimizer.py             # ML-based query optimizer engine
├── visualize_results.py     # Plots model performance
├── test_queries.py          # Query test cases
│
├── query_cost_model.joblib  # Trained RandomForest model
├── model_features.joblib    # Model feature list
├── query_logs_big.csv       # Training dataset (2,000+ queries)
│
├── collect_data.py          # Real data collector (optional)
├── generate_dataset.py      # Synthetic dataset generator
└── schema.sql               # MySQL table schema for query_logs
```


##  Database Schema

```sql
CREATE TABLE query_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    query_text TEXT,
    num_tables INT,
    num_joins INT,
    query_length INT,
    estimated_rows INT,
    execution_time FLOAT
);
```


## ⚡ How to Run

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   *(or manually install)*

   ```bash
   pip install pandas scikit-learn matplotlib mysql-connector-python joblib
   ```

2. **Configure MySQL**
   Edit `config.py`:

   ```python
   DB_CONFIG = {
       'user': 'root',
       'password': 'roy',
       'host': '127.0.0.1',
       'database': 'ml_query_optimizer'
   }
   ```

3. **Generate data**

   ```bash
   python generate_dataset.py
   ```

4. **Train the model**

   ```bash
   python train_model.py
   ```

5. **Visualize model performance**

   ```bash
   python visualize_results.py
   ```

6. **Run the query optimizer**

   ```bash
   python optimizer.py
   ```

7. **Predict single query cost**

   ```bash
   python predict_cost.py
   ```

---

## Example Output (Optimizer)

```
 ML Query Optimizer — choose cheapest execution plan

Enter SQL query:
SELECT c.city, SUM(o.amount) FROM customers c JOIN orders o ON c.id = o.customer_id GROUP BY c.city;

--- Query Plan Comparison ---
Predicted Cost: 22.361 ms → SELECT ... LEFT JOIN ...
Predicted Cost: 18.241 ms → SELECT ... INNER JOIN ...
Predicted Cost: 19.487 ms → SELECT ... ORDER BY RAND() LIMIT 100

Suggested optimal query:
SELECT c.city, SUM(o.amount) FROM customers c INNER JOIN orders o ON c.id = o.customer_id GROUP BY c.city;
Predicted time: 18.241 ms
```


## Key Features

* **CPU-only compatible** (no GPU required)
* **Dynamic optimization** based on learned patterns
* **Modular design** — each component can run independently
* **Explainability:** features correlate with real query complexity metrics


##  Results Summary

| Metric          |                 Value |
|-----------------|----------------------:|
| Dataset Size    |         2,000 queries |
| Model           | RandomForestRegressor |
| MAE             |              ≈ 2.9 ms |
| R² Score        |                0.9140 |
| Inference Speed |      < 1 ms per query |
| DB              |             MySQL 8.0 |


## Future Work

* Integrate **Reinforcement Learning** for plan generation
* Use **real execution plans** (`EXPLAIN FORMAT=JSON`) as features
* Extend to **multi-table optimization** and **index recommendations**
* Deploy via **Streamlit UI** for real-time web demos


## Summary

This project demonstrates how **machine learning can enhance traditional database query optimization**.
By learning from historical data and predicting cost patterns, the system dynamically recommends the most efficient execution plan — bridging the gap between **database systems** and **AI-driven optimization**.
