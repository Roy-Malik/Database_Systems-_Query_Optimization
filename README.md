# Database_Systems-_Query_Optimization
Designed and evaluated a supervised ML pipeline for database query cost estimation, with a comparative analysis against Bao (hybrid learned optimizer). Demonstrated high predictive accuracy while analyzing real-world robustness trade-offs.
This repository contains a complete implementation of a supervised learning–based query cost estimator using Random Forest regression. The system predicts SQL query execution time and recommends lower-cost query variants. The project also includes a comparative analysis against Bao, a hybrid learned optimizer, highlighting real-world robustness trade-offs.

Features

Synthetic SQL workload generation

Feature extraction from query structure and EXPLAIN output

Random Forest–based cost prediction

Query variant generation and ranking

Evaluation using MAE, RMSE, MAPE, and R²

Tech Stack

Python

scikit-learn

SQL

joblib

Project Structure
generate_dataset.py     # Synthetic query log generation
train_model.py          # Feature engineering and model training
optimizer.py            # Query variant generation and cost ranking
visualize_results.py    # Evaluation and plots
query_cost_model.joblib # Trained ML model

Research Context

This implementation follows supervised learning approaches surveyed in recent literature and contrasts them with Bao’s hybrid steering model. The repository is intended as an academic proof-of-concept rather than a production-ready optimizer.

Limitations (Explicit)

Trained on synthetic workloads

Static model (no online learning)

Vulnerable to workload drift and tail-latency failures

Does not replace industrial hybrid optimizers
