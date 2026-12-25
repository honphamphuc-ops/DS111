# Tổng kết tuần 5 · Xây dựng và so sánh mô hình dự đoán giá thuê

Tuần 5 chọn **Random Forest** để dự đoán giá thuê rao theo tháng tại TP.HCM. Trên **5 fold kiểm định chéo**, mô hình đạt MAE trung bình **681.213 đồng/tháng**, thấp hơn **24,8%** so với mốc trung vị khu vực và thấp hơn Ridge **24.716 đồng/tháng**. Cấu hình được chọn gồm **200 cây**, độ sâu tối đa **16**, tối thiểu **5 mẫu mỗi lá**, `max_features=1.0` và seed `42`. [Tổng hợp kiểm định chéo](tong_hop_cv.csv) · [Cấu hình đã lưu](../data/processed/models/model_config.json)

## Dữ liệu và thiết kế so sánh

- Dùng **8.098 tin train thuộc 7.774 nhóm** của phiên bản `DS111-W02-v1`. `GroupKFold` chia train thành 5 fold theo `group_id`, mỗi fold có 1.619–1.620 tin validation. Số nhóm giao giữa train và test bằng 0. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Danh sách fold](../data/processed/train_folds.csv)
- Ridge và Random Forest dùng hai đầu vào gồm **diện tích** (`area_m2`) và **khu vực** (`district`). Giá mục tiêu là `price_vnd`, giữ nguyên đơn vị đồng/tháng. Các bước học tham số tiền xử lý và huấn luyện đều thực hiện trên phần train của từng fold. Mốc cơ sở dùng trung vị giá theo khu vực và dùng trung vị toàn bộ phần huấn luyện nếu gặp khu vực mới. [Bàn giao đặc trưng](ban_giao_dac_trung.md) · [Notebook tuần 5](../notebooks/huan_luyen_mo_hinh.ipynb)
- Chọn cấu hình theo **MAE validation trung bình**, với trọng số bằng nhau giữa 5 fold. RMSE và R² dùng để đọc thêm hiệu năng. **2.021 tin test** được dành cho đánh giá tuần 7. [Bảng kết quả CV](ket_qua_cv.csv) · [Tổng kết đánh giá tuần 7](tong_ket_danh_gia_mo_hinh.md)

## Kết quả theo ngày

| Ngày | Việc đã làm | Đầu ra |
| --- | --- | --- |
| 1 | Kiểm tra khóa train, chia 5 fold theo nhóm và chạy mốc trung vị khu vực. | [Danh sách fold](../data/processed/train_folds.csv) · [Báo cáo ngày 1–2](kiem_dinh_cheo_trung_vi_va_ridge.md) |
| 2 | So sánh 4 cấu hình Ridge trên cùng 5 fold. Cấu hình có MAE thấp nhất dùng `alpha=0.1`. | [Bảng CV ngày 1–2](ket_qua_cv_trung_vi_va_ridge.csv) |
| 3 | Chạy 6 cấu hình Random Forest, thay đổi độ sâu và số mẫu tối thiểu mỗi lá. Thu được 30 điểm theo fold. | [Báo cáo ngày 3](kiem_dinh_cheo_random_forest.md) · [Điểm từng fold](ket_qua_cv.csv) |
| 4 | Tổng hợp **11 cấu hình và 55 điểm theo fold**, chọn theo MAE. Giữ một dự đoán ngoài fold cho mỗi tin và mỗi phương pháp đã chốt. | [Bảng tổng hợp](tong_hop_cv.csv) · [24.294 dự đoán ngoài fold](../data/processed/cv_predictions.csv) |
| 5 | Khớp lại cả ba phương pháp trên toàn bộ train. Lưu mô hình, tham số và kiểm tra dự đoán khi nạp lại. | [Báo cáo ngày 4–5](lua_chon_mo_hinh.md) · [Hồ sơ cấu hình](../data/processed/models/model_config.json) |

## So sánh trên 5 fold validation

| Phương pháp | MAE trung bình (đồng/tháng) | Độ lệch chuẩn MAE (đồng/tháng) | RMSE trung bình (đồng/tháng) | R² trung bình |
| --- | ---: | ---: | ---: | ---: |
| Trung vị khu vực | 905.695 | 13.824 | 1.175.496 | 0,266 |
| Ridge, `alpha=0.1` | 705.929 | 16.698 | 951.381 | 0,519 |
| **Random Forest, độ sâu 16, tối thiểu 5 mẫu mỗi lá** | **681.213** | **14.182** | **919.716** | **0,551** |

Random Forest có MAE thấp hơn Ridge trên cả 5 fold. So với mốc trung vị khu vực, mức giảm MAE là **224.483 đồng/tháng**, tính từ số chưa làm tròn. Hai cấu hình Random Forest kế tiếp chỉ chênh khoảng **170–183 đồng/tháng** so với cấu hình dẫn đầu, nên thứ tự được ghi nhận theo tiêu chí MAE đã chốt. [Điểm từng fold](ket_qua_cv.csv) · [Báo cáo chọn mô hình](lua_chon_mo_hinh.md)

## Đối soát và bàn giao

- Từ **24.294 dự đoán ngoài fold**, đã đối chiếu lại MAE, RMSE và R² cho 3 phương pháp đã chọn trên từng fold. Bảng tổng hợp 11 cấu hình khớp phép tính từ 55 dòng kết quả. Đã kiểm **9 mã SHA-256** của đầu vào và mô hình theo hồ sơ cấu hình. [Dự đoán ngoài fold](../data/processed/cv_predictions.csv) · [Bảng tổng hợp CV](tong_hop_cv.csv) · [Hồ sơ cấu hình](../data/processed/models/model_config.json)
- Hồ sơ cuối tuần ghi nhận lần chạy lại đủ **9 ô mã** trên bản sao tái tạo đúng SHA-256 của **6 bảng CSV, 3 tệp mô hình và 1 tệp cấu hình**. Khi nạp lại, các dự đoán từ mô hình lưu đã được đối chiếu, gồm cả một ca khu vực chưa gặp. [Notebook tuần 5](../notebooks/huan_luyen_mo_hinh.ipynb) · [Báo cáo ngày 4–5](lua_chon_mo_hinh.md)
- Tuần 6 dùng đúng cấu hình Random Forest và danh sách fold để giải thích dự đoán trên validation. Tuần 7 dùng ba phương pháp đã khớp trên train để chấm cùng tập test giữ riêng. [Tổng kết tuần 6](tong_ket_giai_thich_mo_hinh.md) · [Tổng kết tuần 7](tong_ket_danh_gia_mo_hinh.md)
- Các mô hình bàn giao gồm mốc trung vị, pipeline Ridge và pipeline Random Forest. Hai pipeline chứa cả bước tiền xử lý và mô hình. [Trung vị khu vực](../data/processed/models/district_median.json) · [Ridge](../data/processed/models/ridge.joblib) · [Random Forest](../data/processed/models/random_forest.joblib)
