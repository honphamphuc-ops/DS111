# Tuần 5 · Ngày 3 · Kiểm định chéo Random Forest

Đã chạy **6 cấu hình Random Forest trên 5 fold theo `group_id`**, thu được 30 dòng chỉ số Random Forest. Mỗi cấu hình được chấm trên cùng 8.098 tin train thuộc 7.774 nhóm của phiên bản `DS111-W02-v1`. Mã tin validation của từng fold khớp với mốc trung vị khu vực và Ridge ở ngày 1–2. [Danh sách fold](../data/processed/train_folds.csv) · [Báo cáo ngày 1–2](kiem_dinh_cheo_trung_vi_va_ridge.md)

## Cấu hình và cách kiểm tra

Random Forest dùng `area_m2` và `district`; mục tiêu là giá thuê rao `price_vnd` theo VND/tháng. Mỗi lượt tạo pipeline mới và khớp bộ chuẩn hóa, mã hóa khu vực và mô hình trên phần huấn luyện của fold. Sáu cấu hình có chung 200 cây, `max_features=1.0`, seed `42` và `n_jobs=1`. Lưới thử thay đổi độ sâu tối đa và số mẫu tối thiểu ở lá. Mỗi fold có 1.619–1.620 tin validation và số nhóm giao với phần huấn luyện bằng 0. [Notebook đã chạy](../notebooks/huan_luyen_mo_hinh.ipynb)

## Kết quả của sáu cấu hình

| Độ sâu tối đa | Số mẫu tối thiểu ở lá | MAE trung bình (đồng/tháng) | Độ lệch chuẩn MAE (đồng/tháng) | RMSE trung bình (đồng/tháng) | R² trung bình |
| --- | ---: | ---: | ---: | ---: | ---: |
| 16 | 5 | **681.213** | 14.182 | 919.716 | 0,5505 |
| Không giới hạn | 5 | 681.382 | 15.144 | 920.570 | 0,5497 |
| 16 | 2 | 681.396 | 12.596 | 919.713 | 0,5505 |
| Không giới hạn | 2 | 685.027 | 13.929 | 924.947 | 0,5455 |
| 8 | 5 | 710.214 | 15.367 | 951.154 | 0,5192 |
| 8 | 2 | 711.976 | 14.623 | 953.037 | 0,5173 |

Các giá trị trung bình lấy trọng số bằng nhau giữa 5 fold. Độ lệch chuẩn MAE là độ lệch chuẩn mẫu giữa các fold. Theo chỉ số MAE đã chốt, `max_depth=16` và `min_samples_leaf=5` đứng đầu. Hai cấu hình kế tiếp chỉ chênh khoảng **170–183 đồng/tháng**. So với Ridge tốt nhất, cấu hình Random Forest dẫn đầu giảm MAE khoảng **24.716 đồng/tháng**. [Kết quả từng fold](ket_qua_cv.csv) · [Bảng tổng hợp](tong_hop_cv.csv)

Bảng `ket_qua_cv.csv` có **55 dòng**, gồm 5 dòng trung vị khu vực, 20 dòng Ridge và 30 dòng Random Forest. Đây là đầu vào để chốt cấu hình ở ngày 4 và huấn luyện lại trước khi bàn giao. [Báo cáo ngày 4–5](lua_chon_mo_hinh.md)
