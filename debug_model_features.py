from pathlib import Path
import pandas as pd

from src.models.traditional.random_forest import RandomForestModel

print("=" * 80)
print("LOADING RANDOM FOREST MODEL")
print("=" * 80)

rf = RandomForestModel()
rf.load()

expected = list(rf.model.feature_names_in_)

print(f"\nModel expects {len(expected)} features.\n")

print("=" * 80)
print("SELECT A RAW CSV")
print("=" * 80)

raw_folder = Path("data/raw")

csv_files = list(raw_folder.glob("*.csv"))

for i, file in enumerate(csv_files):
    print(f"[{i}] {file.name}")

choice = int(input("\nEnter file number: "))

df = pd.read_csv(csv_files[choice])

df.columns = df.columns.str.strip()

uploaded = list(df.columns)

print("\nUploaded Features:", len(uploaded))
print("Expected Features:", len(expected))

missing = [c for c in expected if c not in uploaded]
extra = [c for c in uploaded if c not in expected]

print("\n" + "=" * 80)
print("MISSING FEATURES")
print("=" * 80)

for c in missing:
    print(c)

print("\n" + "=" * 80)
print("EXTRA FEATURES")
print("=" * 80)

for c in extra:
    print(c)

print("\nDone.")