import warnings

warnings.filterwarnings("ignore")

from joblib import load

from predict_cost import generate_query_variants, evaluate_variants
from test_queries import test_queries


def main():
    print("\nML Query Optimizer — choose cheapest execution plan")
    print("=" * 70)

    model = load("query_cost_model.joblib")
    features = load("model_features.joblib")

    for idx, q in enumerate(test_queries, start=1):
        print(f"\nQuery {idx}: {q}")
        print("-" * 70)

        variants = generate_query_variants(q)
        ranked = evaluate_variants(model, features, variants)

        print("\nQuery Plan Comparison:")
        for plan, cost in ranked:
            print(f"Predicted Cost: {cost:.3f} ms → {plan}")

        best_query, best_cost = ranked[0]

        print("\nSuggested optimal query:")
        print(best_query)
        print(f"Predicted time: {best_cost:.3f} ms")
        print("-" * 70)

    print("\nOptimization Complete")
    print("=" * 70)


if __name__ == "__main__":
    main()
