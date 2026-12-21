from pathlib import Path


RANDOM_STATE = 42
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "wifi_localization.csv"
FEATURE_COLS = ['Wifi1', 'Wifi2', 'Wifi3', 'Wifi4', 'Wifi5', 'Wifi6', 'Wifi7']
TARGET_COL = 'Room'
