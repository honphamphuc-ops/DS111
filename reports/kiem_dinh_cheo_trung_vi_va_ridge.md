# Tuần 5 · Ngày 1–2 · Chia fold, mốc trung vị và Ridge

Đã kiểm tra SHA-256 của ba tệp bàn giao tuần 4 và nối một-một **8.098 tin train thuộc 7.774 nhóm** của phiên bản `DS111-W02-v1`. Dự đoán dùng `price_vnd` theo VND/tháng. Kết quả bên dưới được tính trên phần validation của 5 fold trong tập train. [Biên bản bàn giao tuần 4](ban_giao_dac_trung.md) · [Notebook đã chạy](../notebooks/huan_luyen_mo_hinh.ipynb)

## Ngày 1 · Chia fold và chạy mốc trung vị khu vực

Sau khi sắp theo `record_id`, `GroupKFold(n_splits=5)` đưa mỗi `group_id` trọn vào một fold validation. Mỗi tin được chấm đúng một lần cho mỗi cấu hình. Số nhóm giao giữa phần huấn luyện và validation của từng fold bằng 0. [Danh sách fold](../data/processed/train_folds.csv)

| Fold | Tin huấn luyện | Tin validation | Nhóm validation | Kaggle trong validation | Phongtro123 trong validation |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 6.478 | 1.620 | 1.555 | 824 | 796 |
| 2 | 6.478 | 1.620 | 1.555 | 824 | 796 |
| 3 | 6.478 | 1.620 | 1.555 | 825 | 795 |
| 4 | 6.479 | 1.619 | 1.554 | 824 | 795 |
| 5 | 6.479 | 1.619 | 1.555 | 823 | 796 |

Mốc cơ sở lấy trung vị giá rao theo khu vực từ phần huấn luyện của từng fold. Đối chiếu ở fold 1 cho thấy trung vị Quận 7 là **3.700.000 đồng/tháng**. Khu vực mới giả lập và ô khu vực thiếu đều nhận giá dự phòng **3.500.000 đồng/tháng**, là trung vị toàn phần huấn luyện của fold 1. Trên validation thực tế, cả 8.098 tin đều tra được giá theo khu vực. [Notebook](../notebooks/huan_luyen_mo_hinh.ipynb)

## Ngày 2 · Kiểm định chéo Ridge

Ridge dùng `area_m2` và `district`, bốn giá trị `alpha`, bộ giải LSQR và hệ số chặn. Mỗi lượt tạo pipeline mới, khớp chuẩn hóa và mã hóa khu vực trên phần huấn luyện, rồi dự đoán phần validation tương ứng.

| Phương pháp | MAE trung bình (đồng/tháng) | Độ lệch chuẩn MAE (đồng/tháng) | RMSE trung bình (đồng/tháng) | R² trung bình |
| --- | ---: | ---: | ---: | ---: |
| Trung vị khu vực | 905.695 | 13.824 | 1.175.496 | 0,266 |
| Ridge · alpha 0,1 | **705.929** | 16.698 | 951.381 | 0,519 |
| Ridge · alpha 1 | 705.977 | 16.724 | 951.383 | 0,519 |
| Ridge · alpha 10 | 707.425 | 16.867 | 952.320 | 0,518 |
| Ridge · alpha 100 | 726.177 | 16.430 | 970.349 | 0,500 |

Các chỉ số trung bình lấy trọng số bằng nhau giữa 5 fold. Độ lệch chuẩn dùng công thức độ lệch chuẩn mẫu. Ridge `alpha=0,1` có MAE thấp nhất trong bốn cấu hình đã thử, giảm khoảng **199.766 đồng/tháng (22,1%)** so với mốc trung vị. Chênh lệch giữa `alpha=0,1` và `alpha=1` khoảng **49 đồng/tháng**. Việc chọn mô hình chính diễn ra sau khi có kết quả Random Forest trên cùng fold. [Bảng điểm từng fold](ket_qua_cv_trung_vi_va_ridge.csv)

Đã lưu **25 dòng chỉ số theo fold** và **40.490 dự đoán validation** cho mốc cơ sở và bốn cấu hình Ridge. Mỗi dòng dự đoán ghi mã tin, cấu hình, fold, giá thật, giá dự đoán và phần dư bằng giá thật trừ giá dự đoán. [Dự đoán validation](../data/processed/cv_predictions_baseline_ridge.csv) · [Kế hoạch tuần 5](../docs/ke-hoach/xay-dung-va-so-sanh-mo-hinh.md)
