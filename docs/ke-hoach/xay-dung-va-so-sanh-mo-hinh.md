# Tuần 5 · Xây dựng và so sánh mô hình

[Kế hoạch các giai đoạn](./) · [Bàn giao tuần 4](../../reports/ban_giao_dac_trung.md) · [Tuần 6 · Giải thích mô hình](giai-thich-mo-hinh.md)

**Mục tiêu** · So sánh trung vị theo khu vực, Ridge và Random Forest bằng cùng 5 fold, chọn mô hình theo MAE và lưu ba cấu hình để tái lập. Nhãn `price_vnd` là giá thuê rao theo VND/tháng. Hết tuần 5 cần có kết quả theo fold, quyết định chọn mô hình và các tệp nạp lại được.

**Đầu vào đã có** · Phiên bản `DS111-W02-v1` gồm 8.098 tin train thuộc 7.774 nhóm. Bảng đặc trưng tuần 4 có `record_id`, `area_m2`, `district`. Giá, nguồn và nhóm lấy từ dữ liệu sạch khi nối theo mã. Tập test gồm 2.021 tin được dành cho tuần 7. [Bảng đặc trưng](../../data/processed/features_train.csv) · [Dữ liệu sạch](../../data/processed/rentals_clean.csv) · [Danh sách chia](../../data/processed/split.csv) · [Mã pipeline](../../scripts/build_features.py)

Các đường dẫn trong bảng và các bước dưới đây tính từ gốc dự án. Kết quả huấn luyện và tên tệp đầu ra bên dưới là các hạng mục cần thực hiện trong tuần.

**Kết quả ngày 1–2** · Đã tạo 5 fold, chạy mốc trung vị khu vực và 4 cấu hình Ridge. [Báo cáo ngày 1–2](../../reports/kiem_dinh_cheo_trung_vi_va_ridge.md) · [Notebook](../../notebooks/huan_luyen_mo_hinh.ipynb)

**Kết quả ngày 3** · Đã đối chiếu sáu cấu hình Random Forest trên cùng 5 fold với Ridge và mốc trung vị khu vực. [Báo cáo ngày 3](../../reports/kiem_dinh_cheo_random_forest.md)

**Kết quả ngày 4–5** · Đã chọn Random Forest theo MAE validation và lưu cả ba phương pháp để bàn giao. [Báo cáo lựa chọn mô hình](../../reports/lua_chon_mo_hinh.md)

[Tổng kết tuần 5](../../reports/tong_ket_huan_luyen_mo_hinh.md)

## Lịch thực hiện

| Ngày | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| 1 · Chia fold và tạo mốc | Ba CSV đầu vào và hồ sơ phiên bản | Nối dữ liệu train, tạo 5 fold theo nhóm, chạy trung vị khu vực và thử quy tắc dự phòng. | `data/processed/train_folds.csv`, phần mốc cơ sở trong `notebooks/huan_luyen_mo_hinh.ipynb`. |
| 2 · Ridge | Fold cố định và pipeline tuần 4 | Chạy các giá trị `alpha` theo cùng công thức sai số, lưu dự đoán validation. | Kết quả Ridge theo fold trong notebook. |
| 3 · Random Forest | Cùng fold, đặc trưng và cách chấm | Thử lưới tham số nhỏ đã ghi trước, đối chiếu mã validation giữa các phương pháp. | `reports/ket_qua_cv.csv` gồm cả ba phương pháp. |
| 4 · Tổng hợp và chọn | Điểm CV và dự đoán validation | Tổng hợp MAE, độ dao động và mức cải thiện so với mốc. Chốt cấu hình cho từng họ mô hình và chọn phương pháp chính. | `reports/tong_hop_cv.csv`, `data/processed/cv_predictions.csv`, bản quyết định trong `reports/lua_chon_mo_hinh.md`. |
| 5 · Huấn luyện lại và lưu | Cấu hình đã chốt và toàn bộ train | Khớp lại ba phương pháp, lưu tệp, nạp lại và kiểm dự đoán. Ghi cách tái tạo mô hình từng fold cho tuần 6. | `data/processed/models/`, notebook đã chạy, báo cáo chọn mô hình hoàn chỉnh. |

## Ngày 1 · Chia fold và đo mốc trung vị khu vực

1. Đối chiếu SHA-256 của ba CSV với báo cáo tuần 4. Lọc danh sách `split=train`, nối bảng đặc trưng và nhãn bằng `record_id` với kiểm tra một-một. Đối chiếu `group_id` giữa danh sách chia và bộ sạch. Xác nhận đủ 8.098 mã, 7.774 nhóm, giá hữu hạn và dương.
2. Sắp theo `record_id` rồi chạy `GroupKFold(n_splits=5)` với `group_id`. Đánh số fold từ 1 đến 5. Cột `fold` ghi fold mà tin thuộc phần validation, còn phần huấn luyện của fold đó gồm các tin có chỉ số khác. Lưu `record_id, group_id, fold`. Kiểm một mã có đúng một fold, mỗi nhóm nằm trọn trong một fold và số nhóm giao giữa huấn luyện và validation bằng 0. Lần kiểm tra trên dữ liệu bàn giao cho 1.620 tin validation ở ba fold đầu và 1.619 ở hai fold cuối. Ghi thêm số tin theo nguồn trong từng fold để tiện kiểm tra.
3. Cho mỗi fold, tính trung vị `price_vnd` theo `district` trên phần huấn luyện của fold. Dự đoán bằng trung vị toàn phần huấn luyện khi khu vực thiếu hoặc chưa có trong bảng trung vị. Ghi số tin validation dùng quy tắc dự phòng. Thử bằng một khu vực giả và đối chiếu tay trung vị của ít nhất một khu vực có dữ liệu.

**Đầu ra đạt yêu cầu** · `train_folds.csv` có 8.098 dòng và 5 fold hợp lệ. Notebook có dự đoán mốc cơ sở và chỉ số của từng fold.

## Ngày 2 · Huấn luyện Ridge

1. Dùng `area_m2` và `district` làm đầu vào. Tạo pipeline mới từ `make_model_pipeline(estimator)` cho từng cấu hình và fold. Pipeline tuần 4 chuẩn hóa diện tích, điền nhãn khu vực thiếu và mã hóa one-hot. Khớp toàn bộ pipeline trên phần huấn luyện của fold rồi dự đoán validation.
2. Lưới đề xuất gồm `alpha` bằng `0.1`, `1`, `10`, `100`, với `solver='lsqr'` và `fit_intercept=True`. Ghi cấu hình cuối cùng trước khi chạy CV. Dùng `price_vnd` trực tiếp cho so sánh chính. Giữ `record_id` để ghép giá thật với giá dự đoán và `group_id` để chia fold.
3. Tính MAE là trung bình của `abs(actual_vnd - predicted_vnd)`. Tính thêm RMSE và R² trên cùng các dòng. MAE và RMSE dùng VND/tháng. R² không có đơn vị. Kiểm dự đoán hữu hạn, đúng số lượng và đúng thứ tự khóa.

**Đầu ra đạt yêu cầu** · Mỗi cấu hình Ridge có đủ 5 kết quả validation và dự đoán ghép được về từng mã tin.

## Ngày 3 · Huấn luyện Random Forest và kiểm so sánh

1. Dùng cùng bảng đầu vào, fold và cách tạo pipeline. Lưới đề xuất cố định `n_estimators=200`, `max_features=1.0`, `random_state=42`, thử `max_depth` bằng `8`, `16`, `None` và `min_samples_leaf` bằng `2`, `5`. Ghi cấu hình đã chạy và thời gian tính trong notebook.
2. Đối chiếu tập mã validation của mốc cơ sở, Ridge và Random Forest trong từng fold. Chấm MAE, RMSE và R² theo đúng hàm dùng ngày 2. Ghi cấu hình không chạy được và nguyên nhân để sửa trước khi tổng hợp.
3. Nếu thử ngày đăng, phường/xã hoặc từ khóa tiện nghi, dùng phạm vi dữ liệu đã chốt ở tuần 4 và chạy bộ tối thiểu đối chứng trên đúng tập con, cùng các fold tương ứng. Ghi cỡ mẫu và đánh dấu kết quả là thử nghiệm phụ. Nếu thử `log1p(price_vnd)`, đưa dự đoán về VND bằng `expm1` trước khi tính chỉ số.

**Đầu ra đạt yêu cầu** · `ket_qua_cv.csv` có một dòng cho mỗi tổ hợp mô hình, cấu hình và fold, với `model`, `params`, `fold`, `n_validation`, `mae_vnd`, `rmse_vnd`, `r2`. Nếu chạy đủ lưới đề xuất, bảng so sánh chính có 55 dòng.

## Ngày 4 · Chốt cấu hình và mô hình chính

1. Tính trung bình MAE của 5 fold với trọng số bằng nhau và độ lệch chuẩn mẫu giữa các fold. Báo cáo thêm trung bình RMSE, R² và số tin dùng để chấm. Tính mức giảm MAE so với mốc khu vực bằng `MAE_moc - MAE_mo_hinh`, sao cho số dương biểu thị cải thiện. Tỷ lệ phần trăm dùng MAE của mốc làm mẫu số.
2. Chọn cấu hình có MAE trung bình thấp nhất trong từng họ Ridge và Random Forest. So ba phương pháp đã chốt theo cùng chỉ số, kể cả mốc cơ sở. Nếu đồng hạng, ưu tiên độ dao động MAE thấp hơn rồi đến phương pháp đơn giản hơn. Ghi chênh lệch và số liệu từng fold khi điểm gần nhau. Đây là kết quả dùng để chọn mô hình. Điểm đánh giá cuối được tính trên test ở tuần 7.
3. Lưu dự đoán ngoài fold của ba phương pháp đã chốt với `record_id`, `model`, `fold`, `actual_vnd`, `predicted_vnd`, `residual_vnd`. Dùng `residual_vnd = actual_vnd - predicted_vnd` để đồng nhất với tuần 7. Kiểm mỗi phương pháp có đúng 8.098 dự đoán cho 8.098 mã và có thể tính lại MAE từng fold từ bảng này.

**Đầu ra đạt yêu cầu** · `tong_hop_cv.csv` có `model`, `params`, `n_folds`, `mean_mae_vnd`, `sd_mae_vnd`, `mean_rmse_vnd`, `mean_r2`, `mae_gain_vs_baseline_vnd`. Báo cáo nêu tên phương pháp chính, cấu hình và bằng chứng từ CV. `cv_predictions.csv` có 24.294 dòng cho ba phương pháp đã chốt.

## Ngày 5 · Lưu mô hình và bàn giao

1. Huấn luyện lại Ridge và Random Forest với cấu hình đã chốt trên toàn bộ 8.098 tin train. Tính lại bảng trung vị khu vực và trung vị toàn train cho mốc cơ sở.
2. Lưu trong `data/processed/models/` gồm `ridge.joblib`, `random_forest.joblib`, `district_median.json` và `model_config.json`. Hai tệp `.joblib` chứa pipeline đã khớp. Tệp trung vị lưu bảng theo khu vực và giá dự phòng. `model_config.json` ghi mô hình chính, cấu hình của cả ba phương pháp, thứ tự đặc trưng, quy tắc mục tiêu, seed, phiên bản thư viện, mã SHA-256 của đầu vào và bảng fold.
3. Nạp lại trong phiên Python mới và dự đoán một số dòng train chỉ có hai cột đặc trưng. So sánh đầu ra với dự đoán trước khi lưu. Kiểm thêm khu vực mới theo quy tắc của từng phương pháp. Hoàn thiện `lua_chon_mo_hinh.md` cùng hướng dẫn chạy notebook và liên kết các tệp xuất.
4. Tuần 6 nhận cấu hình, fold và dự đoán ngoài fold để tái tạo mô hình từng fold. Tuần 7 nhận các mô hình đã khớp trên toàn train để chấm trên tập test.

## Nghiệm thu

- [x] Mọi phương pháp dùng chung 5 fold. Mỗi nhóm nằm trong một fold và chỉ số CV tái tính được từ dự đoán validation.
- [x] Kết quả chính cùng đo trên giá thuê theo VND/tháng. Báo cáo ghi MAE trung bình, độ lệch chuẩn và lý do chọn.
- [x] Nạp lại được cả ba phương pháp. Hồ sơ cấu hình đủ để tuần 6 tái tạo một pipeline mới trong mỗi fold.
- [x] Toàn bộ phép huấn luyện, chọn tham số và so sánh dùng các mã train của phiên bản đã chốt.
