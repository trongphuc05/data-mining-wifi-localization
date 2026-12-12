import pandas as pd
from src.config import DATA_PATH, FEATURE_COLS, TARGET_COL

def load_wifi_data(path=DATA_PATH):
    df = pd.read_csv(path)
    X = df[FEATURE_COLS]
    y = df[TARGET_COL]
    return X, y, df
