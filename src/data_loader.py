import pandas as pd

from src.config import DATA_PATH, FEATURE_COLS, TARGET_COL


def load_wifi_data(path=DATA_PATH):
    df = pd.read_csv(path)
    required_columns = FEATURE_COLS + [TARGET_COL]
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {missing_columns}")

    X = df[FEATURE_COLS]
    y = df[TARGET_COL]
    return X, y, df
