from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = PROJECT_ROOT / "data" / "raw" / "D08 - wifi_localization.xlsx"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "wifi_localization.csv"
SHEET_NAME = "wifi_localization"
COLUMNS = [f"Wifi{i}" for i in range(1, 8)] + ["Room"]
EXPECTED_ROWS = 2000


def prepare_wifi_data():
    # Check available sheets and read raw rows without a header.
    with pd.ExcelFile(RAW_PATH) as excel_file:
        print("Các sheet trong file Excel:", excel_file.sheet_names)
        if SHEET_NAME not in excel_file.sheet_names:
            raise ValueError(f"Không tìm thấy sheet '{SHEET_NAME}' trong {RAW_PATH}")

        df = pd.read_excel(excel_file, sheet_name=SHEET_NAME, header=None)

    # Validate the expected dataset size before exporting.
    if df.shape != (EXPECTED_ROWS, len(COLUMNS)):
        raise ValueError(
            f"Dữ liệu cần có {EXPECTED_ROWS} dòng và {len(COLUMNS)} cột; "
            f"nhận được {df.shape[0]} dòng và {df.shape[1]} cột."
        )

    # Apply standard names and omit the pandas index in the CSV.
    df.columns = COLUMNS
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Đã xuất {len(df)} dòng, {len(df.columns)} cột tới: {OUTPUT_PATH}")


if __name__ == "__main__":
    prepare_wifi_data()
