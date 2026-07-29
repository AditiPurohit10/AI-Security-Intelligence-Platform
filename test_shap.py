"""
Test SHAP Explainer
"""

from src.core.data_loader import DataLoader
from src.explainability.shap_explainer import SHAPExplainer


def main():

    print("=" * 80)
    print("LOADING TRAINING DATA")
    print("=" * 80)

    X_train, y_train = DataLoader.get_train_data()

    print(f"Training Shape : {X_train.shape}")

    print("=" * 80)
    print("INITIALIZING SHAP")
    print("=" * 80)

    explainer = SHAPExplainer()

    print("=" * 80)
    print("GENERATING FEATURE IMPORTANCE")
    print("=" * 80)

    importance = explainer.top_features(
        X_train.head(100)
    )

    print()
    print("=" * 80)
    print("TOP FEATURES")
    print("=" * 80)
    print(importance)
    print("=" * 80)


if __name__ == "__main__":
    main()