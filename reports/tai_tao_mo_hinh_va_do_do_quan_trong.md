# Tuần 6 · Ngày 1–2 · Tái tạo mô hình và đo độ quan trọng

Đã tái tạo **Random Forest trên cả 5 fold** của phiên bản `DS111-W02-v1`. Các dự đoán của 8.098 tin validation khớp với dự đoán ngoài fold tuần 5 trong sai số số học `1e-8` VND. MAE gốc trung bình là **681.213 đồng/tháng**. [Cấu hình tuần 5](../data/processed/models/model_config.json) · [Notebook đã chạy](../notebooks/giai_thich_mo_hinh.ipynb)

## Ngày 1 · Đối chiếu mô hình trên từng fold

Đã kiểm SHA-256 của đầu vào và mã pipeline theo hồ sơ tuần 5. Mỗi Random Forest có 200 cây, độ sâu tối đa 16, tối thiểu 5 mẫu mỗi lá và seed 42. Pipeline của mỗi fold được khớp riêng trên phần huấn luyện. Số nhóm giao giữa phần huấn luyện và validation của từng fold bằng 0. [Danh sách fold](../data/processed/train_folds.csv) · [Dự đoán ngoài fold tuần 5](../data/processed/cv_predictions.csv)

| Fold | Tin huấn luyện | Tin validation | Nhóm validation | MAE gốc (đồng/tháng) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 6.478 | 1.620 | 1.555 | 696.101 |
| 2 | 6.478 | 1.620 | 1.555 | 660.698 |
| 3 | 6.478 | 1.620 | 1.555 | 675.658 |
| 4 | 6.479 | 1.619 | 1.554 | 692.663 |
| 5 | 6.479 | 1.619 | 1.555 | 680.942 |

## Ngày 2 · Đo mức tăng MAE khi hoán vị từng cột

Hoán vị lần lượt `area_m2` và `district` trên bảng validation trước one-hot, giữ giá thật và cột còn lại theo đúng dòng. Mỗi cặp fold–đặc trưng được đo 10 lần. Seed là `42 + fold`, tương ứng 43–47. Hai phép đo trong cùng lần lặp dùng chung thứ tự hoán vị và mỗi phép chỉ xáo trộn một cột. Kết quả là MAE sau hoán vị trừ MAE gốc. [Bảng độ quan trọng theo fold](do_quan_trong_dac_trung.csv)

| Fold | MAE tăng khi hoán vị diện tích (đồng/tháng) | MAE tăng khi hoán vị khu vực (đồng/tháng) |
| ---: | ---: | ---: |
| 1 | 436.369 | 301.588 |
| 2 | 430.308 | 305.075 |
| 3 | 430.696 | 305.753 |
| 4 | 423.052 | 304.485 |
| 5 | 418.149 | 288.476 |

Hoán vị diện tích làm MAE tăng nhiều hơn hoán vị khu vực ở cả năm fold. Các con số mô tả mức độ Random Forest dựa vào từng cột trên validation. Notebook giữ 100 mức tăng MAE theo lần lặp. CSV ghi trung bình và độ lệch chuẩn mẫu của 10 lần lặp cho mỗi cặp fold–đặc trưng, cùng MAE gốc và cỡ mẫu. Bảng này là đầu vào cho biểu đồ và phần tổng hợp giữa các fold ở ngày 3. [Notebook](../notebooks/giai_thich_mo_hinh.ipynb) · [Kế hoạch tuần 6](../docs/ke-hoach/giai-thich-mo-hinh.md)
