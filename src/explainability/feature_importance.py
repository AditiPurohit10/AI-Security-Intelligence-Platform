def feature_importance(self, X: pd.DataFrame):

    logger.info("Calculating SHAP feature importance...")

    shap_values = self.explainer(X)

    print("=" * 80)
    print("TYPE:", type(shap_values))
    print()

    print("VALUES SHAPE:")
    print(shap_values.values.shape)
    print()

    print("FEATURES:", len(X.columns))
    print(X.columns.tolist())
    print("=" * 80)

    return None