from src.core.data_loader import DataLoader

from src.inference.stacking_predictor import StackingPredictor

X_test, y_test = DataLoader.get_test_data()

predictor = StackingPredictor()

result = predictor.predict(

    X_test.iloc[[0]]

)

print(result)