import pandas as pd

from src.utils.config import TRAIN_DATA, TARGET_COLUMN

train = pd.read_csv(TRAIN_DATA)

print("=" * 80)
print("Training Dataset Label Distribution")
print("=" * 80)

print(train[TARGET_COLUMN].value_counts())

print("\nNumber of Classes:", train[TARGET_COLUMN].nunique())