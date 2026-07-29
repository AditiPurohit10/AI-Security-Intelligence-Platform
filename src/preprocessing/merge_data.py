import pandas as pd

from src.utils.config import RAW_DATA_PATH, MERGED_DATASET


def load_all_csv():
    """
    Load all CSV files from the raw data folder.
    """
    csv_files = sorted(RAW_DATA_PATH.glob("*.csv"))

    print(f"Found {len(csv_files)} CSV files")

    return csv_files


def merge_all_csv():
    """
    Merge all CSV files into one DataFrame.
    """

    csv_files = load_all_csv()

    dataframes = []

    for file in csv_files:

        print(f"Reading {file.name}")

        df = pd.read_csv(file)

        dataframes.append(df)

    merged_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    return merged_df


def save_dataset(df):
    """
    Save merged dataset.
    """

    MERGED_DATASET.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(MERGED_DATASET, index=False)

    print(f"\nDataset saved to:\n{MERGED_DATASET}")


if __name__ == "__main__":

    merged_dataset = merge_all_csv()

    print("\nDataset merged successfully!")

    print(f"Rows    : {merged_dataset.shape[0]:,}")
    print(f"Columns : {merged_dataset.shape[1]}")

    save_dataset(merged_dataset)