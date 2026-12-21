# WiFi Localization - Data Mining Project

Dự án Khai thác dữ liệu xác định vị trí phòng trong nhà dựa trên cường độ tín hiệu của 7 router WiFi.

## Cấu trúc thư mục
- `data/raw/`: Dữ liệu gốc `.xlsx`
- `data/processed/`: Dữ liệu `.csv` đã chuẩn hóa tên cột (`Wifi1` - `Wifi7`, `Room`)
- `src/`: Các module dùng chung (`config.py`, `data_loader.py`)
- `notebooks/`: Các notebook thực nghiệm theo từng giai đoạn
- `reports/figures/`: Biểu đồ xuất ra để làm báo cáo/slide

## Chuẩn bị dữ liệu
Chạy lệnh sau từ thư mục gốc để kiểm tra các sheet, đọc sheet `wifi_localization`
và tạo CSV chuẩn từ file Excel:

```bash
python -m src.prepare_data
```

Lệnh xuất `data/processed/wifi_localization.csv` với 2.000 dòng, 8 cột
(`Wifi1`-`Wifi7`, `Room`) và không thêm cột index.

## Mở nhanh trên Google Colab
- [01 - EDA & Visualization](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/01_eda_visualization.ipynb)
- [02 - Classification Models](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/02_classification_models.ipynb)
- [03 - Clustering Evaluation](https://colab.research.google.com/github/trongphuc05/data-mining-wifi-localization/blob/main/notebooks/03_clustering_evaluation.ipynb)

## Liên kết nhanh của Nhóm 4
- **Jira Board (Quản lý tiến độ):** [Mở Jira Project KTDL](https://ut-team-bqoww1pp.atlassian.net/jira/software/projects/KTDL/boards/43/timeline)
- **Google Drive (Dữ liệu, Báo cáo & Slide):** [Mở thư mục Drive Nhóm 4](https://drive.google.com/drive/folders/1vn4lWCQKN4zEb5hI39fk0Eh40gbPTkRO?usp=sharing)
