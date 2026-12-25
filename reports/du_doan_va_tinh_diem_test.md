# Tuần 7 · Ngày 1–2 · Dự đoán và tính điểm trên tập test

Random Forest đã chọn ở tuần 5 đạt **MAE 681.234 đồng/tháng** trên tập test của `DS111-W02-v1`. Kết quả thấp hơn Ridge khoảng **43.026 đồng/tháng** và thấp hơn mốc trung vị khu vực **236.390 đồng/tháng**, tương đương **25,8%** so với mốc. Cả ba phương pháp được chấm trên cùng 2.021 tin. [Bảng điểm test](ket_qua_test.csv) · [Notebook đã chạy](../notebooks/danh_gia_mo_hinh.ipynb)

## Ngày 1 · Tạo dự đoán test

Đã đối chiếu SHA-256 của dữ liệu, danh sách chia, mã tạo đặc trưng và ba tệp mô hình với hồ sơ tuần 5. Tập test có **2.021 mã tin duy nhất thuộc 1.944 nhóm**, gồm 1.020 tin Kaggle và 1.001 tin Phongtro123. Số nhóm giao với train bằng 0. [Hồ sơ cấu hình](../data/processed/models/model_config.json) · [Danh sách chia](../data/processed/split.csv)

Hai pipeline dùng `area_m2` và `district` theo thứ tự đặc trưng đã chốt. Mốc trung vị lấy theo khu vực từ bảng đã lưu trên train. Tất cả tin test tra được trung vị khu vực, nên số dòng dùng trung vị dự phòng bằng 0. Đã xuất **6.063 dòng** gồm mã tin, phương pháp, giá thật, giá dự đoán và phần dư. [Dự đoán test](../data/processed/test_predictions.csv)

## Ngày 2 · Kết quả đánh giá cuối

| Phương pháp | MAE (đồng/tháng) | RMSE (đồng/tháng) | R² | Phần dư trung bình (đồng/tháng) | MAE giảm so với mốc |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Random Forest** | **681.234** | **928.908** | **0,526** | −13.609 | 25,8% |
| Ridge | 724.261 | 980.394 | 0,472 | −12.550 | 21,1% |
| Trung vị khu vực | 917.625 | 1.195.031 | 0,215 | −29.195 | 0,0% |

Phần dư bằng giá rao trừ giá dự đoán. Phần dư trung bình âm ở cả ba phương pháp cho thấy dự đoán trung bình cao hơn giá rao trên tập test. MAE và RMSE đo độ lớn của sai số theo đồng/tháng. R² dùng thang không đơn vị. [Chỉ số chưa làm tròn](ket_qua_test.csv)

| Phương pháp | MAE trung bình CV tuần 5 (đồng/tháng) | MAE test (đồng/tháng) | Test trừ CV (đồng/tháng) |
| --- | ---: | ---: | ---: |
| Random Forest | 681.213 | 681.234 | +22 |
| Ridge | 705.929 | 724.261 | +18.332 |
| Trung vị khu vực | 905.695 | 917.625 | +11.930 |

Chênh lệch được tính từ số chưa làm tròn. MAE CV là trung bình qua năm fold trong tập train. MAE test tính trên toàn bộ 2.021 tin giữ riêng. Random Forest đã được chọn theo CV và có MAE test thấp nhất trong ba phương pháp đã chốt. [Điểm CV theo cấu hình](tong_hop_cv.csv) · [Kế hoạch tuần 7](../docs/ke-hoach/danh-gia-va-ket-luan.md)

Chạy lại đủ bốn ô mã trên bản sao cho cùng SHA-256 của hai bảng CSV. Các mã tin, giá rao, phần dư và chỉ số được tính lại độc lập từ 6.063 dòng dự đoán. [Notebook](../notebooks/danh_gia_mo_hinh.ipynb)
