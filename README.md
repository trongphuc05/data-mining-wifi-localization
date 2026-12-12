# WiFi Localization - Data Mining Project

Dự án Khai thác dữ liệu xác định vị trí phòng trong nhà dựa trên cường độ tín hiệu của 7 router WiFi.

## Cấu trúc thư mục
- `data/raw/`: Dữ liệu gốc `.xlsx`
- `data/processed/`: Dữ liệu `.csv` đã chuẩn hóa tên cột (`Wifi1` - `Wifi7`, `Room`)
- `src/`: Các module dùng chung (`config.py`, `data_loader.py`)
- `notebooks/`: Các notebook thực nghiệm theo từng giai đoạn
- `reports/figures/`: Biểu đồ xuất ra để làm báo cáo/slide

## Mở nhanh trên Google Colab
- [01 - EDA & Visualization](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/01_eda_visualization.ipynb)
- [02 - Classification Models](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/02_classification_models.ipynb)
- [03 - Clustering Evaluation](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/03_clustering_evaluation.ipynb)
