# Tuần 7 · Đánh giá cuối, kết luận và hạn chế

[Kế hoạch các giai đoạn](./) · [Tổng kết tuần 6](../../reports/tong_ket_giai_thich_mo_hinh.md) · [Tuần 8 · Báo cáo và thuyết trình](bao-cao-va-thuyet-trinh.md)

**Mục tiêu** · Đánh giá Random Forest đã chọn ở tuần 5, Ridge và mốc trung vị theo khu vực trên cùng tập test. Đo sai số giá thuê rao theo tháng, xác định nhóm sai nhiều và trả lời các câu hỏi nghiên cứu bằng số liệu có thể truy vết.

**Đầu vào đã chốt** · Phiên bản `DS111-W02-v1` có 8.098 tin train và **2.021 tin test thuộc 1.944 nhóm**. Test gồm 1.020 tin Kaggle và 1.001 tin Phongtro123. Hồ sơ tuần 5 đã ghi đặc trưng `area_m2`, `district`, mục tiêu `price_vnd` và SHA-256 của dữ liệu, quy tắc tạo đặc trưng và các mô hình đã khớp trên toàn train. Các đường dẫn trong lịch tính từ gốc dự án. [Hồ sơ dữ liệu](../../reports/phien_ban_du_lieu.md) · [Hồ sơ mô hình](../../data/processed/models/model_config.json) · [Mã tạo đặc trưng](../../scripts/build_features.py) · [Kết quả giải thích](../../reports/giai_thich_mo_hinh.md)

**Kết quả ngày 1–2** · Đã tạo 6.063 dự đoán và tính điểm của ba phương pháp trên cùng 2.021 tin test. [Báo cáo ngày 1–2](../../reports/du_doan_va_tinh_diem_test.md) · [Notebook](../../notebooks/danh_gia_mo_hinh.ipynb)

**Kết quả ngày 3–4** · Đã phân tích sai số theo ba cách nhóm, vẽ hai biểu đồ test và rà 10 ca Random Forest có sai lệch lớn. [Báo cáo ngày 3–4](../../reports/phan_tich_va_ra_soat_sai_so_test.md)

**Kết quả ngày 5** · Đã chạy lại notebook, đối soát bảng và biểu đồ, trả lời ba câu hỏi nghiên cứu và chốt tệp bàn giao. [Kết luận và hạn chế](../../reports/ket_luan_va_han_che.md)

[Tổng kết tuần 7](../../reports/tong_ket_danh_gia_mo_hinh.md)

## Lịch thực hiện

| Ngày | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| 1 · Tạo dự đoán test | `split.csv`, `rentals_clean.csv`, cấu hình, ba mô hình đã lưu | Kiểm phiên bản, tạo đặc trưng test, chạy dự đoán và nối lại giá rao thực theo mã. | `notebooks/danh_gia_mo_hinh.ipynb`, `data/processed/test_predictions.csv`. |
| 2 · Tính điểm cuối | Dự đoán test và bảng CV tuần 5 | Tính MAE, RMSE, R² và trung bình phần dư. Đối chiếu với mốc trung vị và ghi so sánh CV–test. | `reports/ket_qua_test.csv`. |
| 3 · Phân tích sai số theo nhóm | Dự đoán đã kiểm, khu vực, nguồn và ngưỡng giá train | Tính sai số theo nguồn, khu vực, nhóm giá. Đánh dấu nhóm ít tin và vẽ hai biểu đồ. | `reports/sai_so_theo_nhom.csv`, `reports/figures/thuc_te_vs_du_doan.png`, `reports/figures/phan_du.png`. |
| 4 · Rà các ca sai nhiều | Bảng phần dư, dữ liệu sạch và hồ sơ nguồn | Chọn ca dự đoán thấp và cao theo quy tắc cố định, rà địa bàn, diện tích, giá và độ phủ. | `reports/ra_soat_sai_so_test.csv` và nhận xét trong notebook. |
| 5 · Đối soát và kết luận | Notebook, bảng, hình, báo cáo EDA và giải thích | Chạy lại, kiểm số liệu, trả lời câu hỏi đồ án và ghi giới hạn. | `notebooks/danh_gia_mo_hinh.ipynb` đã chạy, `reports/ket_luan_va_han_che.md` và danh sách tệp bàn giao. |

## Ngày 1 · Khớp mã test và chạy ba phương pháp

1. Đọc `model_config.json`. Kiểm SHA-256 của tệp dữ liệu, bảng chia, mô hình và mã tạo đặc trưng trước khi đánh giá. Xác nhận phiên bản thư viện theo hồ sơ tuần 5 để tái lập. Đọc danh sách `split=test`, xác nhận đúng 2.021 `record_id` duy nhất, 1.944 `group_id` và số nhóm giao với train bằng 0. Nối với dữ liệu sạch một-một theo `record_id` và đối chiếu `group_id`.
2. Tạo dữ liệu đầu vào bằng `build_features`, rồi lấy hai cột theo thứ tự trong `model_config.json`. Giữ `price_vnd` ở bảng đối chiếu nhãn. Nạp `ridge.joblib` và `random_forest.joblib` để gọi `predict`. Với `district_median.json`, tra trung vị theo khu vực và áp dụng trung vị toàn train cho khu vực thiếu hoặc mới. Giữ nguyên các bước tiền xử lý đã khớp và ghi số lần dùng giá dự phòng.
3. Nối giá dự đoán với `price_vnd` theo mã tin. Kiểm một dự đoán hữu hạn cho mỗi cặp `model, record_id` và cùng tập mã giữa ba phương pháp. Xuất phần dư theo `actual_vnd - predicted_vnd`. Phần dư dương biểu thị dự đoán thấp hơn giá rao.

**Đầu ra đạt yêu cầu** · `test_predictions.csv` có đúng **6.063 dòng**, gồm `record_id`, `model`, `actual_vnd`, `predicted_vnd`, `residual_vnd`. Mỗi phương pháp có 2.021 dự đoán. Tên mô hình trong bảng khớp `model_config.json`.

## Ngày 2 · Tính điểm test và đối chiếu với CV

1. Tính **MAE** bằng trung bình trị tuyệt đối của phần dư và **RMSE** bằng căn bậc hai của trung bình bình phương phần dư. Dùng VND/tháng cho cả hai. Tính R² trên cùng các mã test và ghi trung bình phần dư để thấy hướng sai lệch. R² dùng thang không đơn vị và có thể âm.
2. Lấy `MAE_mốc − MAE_mô_hình` để đo mức giảm sai số so với trung vị khu vực. Số dương biểu thị MAE thấp hơn mốc. Tỷ lệ phần trăm dùng MAE của mốc làm mẫu số. Đối chiếu với MAE validation từ tuần 5 và ghi chú rằng điểm CV được tổng hợp qua 5 fold, còn điểm test tính trên toàn bộ tập test giữ riêng.
3. Chốt bảng điểm cho cả ba phương pháp. Giữ Random Forest là mô hình đã chọn bằng CV và báo cáo thứ hạng thực tế trên test. Kết quả test phục vụ đánh giá cuối với tham số đã chốt.

**Đầu ra đạt yêu cầu** · `ket_qua_test.csv` có 3 dòng, với `model`, `n_test`, `n_groups`, `mae_vnd`, `rmse_vnd`, `r2`, `mean_residual_vnd`, `mae_gain_vs_baseline_vnd`. Tính lại ít nhất MAE và RMSE trực tiếp từ các dòng dự đoán trước khi bàn giao.

## Ngày 3 · Phân tích nhóm và vẽ biểu đồ

1. Nối mỗi dự đoán với `source`, `district` và `group_id` của tin test. Tính MAE và trung bình phần dư theo từng nguồn, từng khu vực và từng nhóm giá cho mỗi mô hình. Ghi số tin, số nhóm và cờ `low_n` khi nhóm có dưới 30 tin, theo quy ước EDA. Tổng số tin theo từng cách nhóm của mỗi mô hình phải bằng 2.021. Nếu có khu vực thiếu, giữ một nhóm “Chưa rõ” để tổng vẫn đủ.
2. Dùng các phân vị 25%, 50% và 75% của **8.098 giá train** làm ngưỡng phân nhóm. Kiểm tra trên dữ liệu bàn giao cho ba mốc **2,5, 3,5 và 4,5 triệu đồng/tháng**. Ghi các khoảng ở notebook và báo cáo với quy tắc **dưới 2,5**, **từ 2,5 đến dưới 3,5**, **từ 3,5 đến dưới 4,5**, **từ 4,5 trở lên**. Dùng giá rao thực để gán nhóm khi phân tích sai số.
3. Vẽ giá rao so với giá dự đoán với đường `y=x`, rồi vẽ phần dư theo giá dự đoán với đường ngang ở 0. Hai hình dùng cùng quy ước về đơn vị, chiều phần dư, cỡ mẫu và tên mô hình. Dùng cùng thang trục giữa các khung để so sánh ba phương pháp. Đối chiếu số điểm với bảng xuất và ghi nhận nhóm có sai số cao cùng cỡ mẫu.

**Đầu ra đạt yêu cầu** · `sai_so_theo_nhom.csv` có `model`, `group_type`, `group_value`, `n`, `n_groups`, `mae_vnd`, `mean_residual_vnd`, `low_n`. Hai PNG đọc được và có đơn vị, cỡ mẫu, đường chuẩn và chú thích phần dư.

## Ngày 4 · Rà những trường hợp có sai số cao

1. Từ kết quả Random Forest, lấy tối đa 5 tin có phần dư dương lớn nhất và 5 tin có phần dư âm nhỏ nhất. Dùng `record_id` để ổn định thứ tự khi bằng nhau. Nếu một chiều có ít hơn 5, ghi số ca thực tế đã rà.
2. Đối chiếu giá, diện tích, khu vực, nguồn và đơn vị trong dữ liệu đã chuẩn hóa. Ghi số tin train hỗ trợ trong khu vực hoặc dải giá liên quan. Nếu kiểm được hồ sơ nguồn có sẵn, ghi dấu hiệu cụ thể. Dùng từ “chưa xác minh” khi bằng chứng chỉ cho thấy một khả năng, chẳng hạn khác biệt tiện nghi hoặc phân khúc phòng.
3. Xuất bảng ví dụ có mã A, B hoặc mã tương tự. Ghi nhóm sai lệch, giá rao, dự đoán, phần dư, nguồn, khu vực và nhận xét. Dùng `record_id` trong notebook để truy vết nội bộ. Kết nối nhận xét với cỡ mẫu và độ phủ ở tuần 3–6.

**Đầu ra đạt yêu cầu** · `ra_soat_sai_so_test.csv` có `case_id`, `error_direction`, `source`, `district`, `area_m2`, `actual_vnd`, `predicted_vnd`, `residual_vnd`, `check_result`, `note`. Kết luận về từng ca dựa trên trường dữ liệu hoặc dấu vết được đối chiếu.

## Ngày 5 · Kết luận và bàn giao tuần 8

1. Chạy lại notebook theo thứ tự với dữ liệu và mô hình đã chốt. Kiểm số mã, số nhóm, bảng điểm, định nghĩa nhóm giá, phép tính phần dư và đơn vị biểu đồ. Kiểm các bảng và hình dùng để viết kết luận truy về được phép tính trong notebook.
2. Viết `ket_luan_va_han_che.md` theo ba câu hỏi đồ án. Dùng EDA để trả lời giá khác nhau theo khu vực ra sao. Dùng tuần 6 để trình bày diện tích và khu vực ảnh hưởng thế nào tới dự đoán của mô hình, cùng độ phủ tiện nghi quan sát được. Dùng tập test để báo sai số của cả ba phương pháp và các nhóm có sai số cao.
3. Nêu phạm vi giá rao, kỳ tháng giả định của Kaggle, khác biệt thời kỳ và cách lấy mẫu giữa hai nguồn, nhóm địa bàn ít tin và độ phủ tiện nghi. Bàn giao notebook, hai bảng điểm, bảng rà ca, biểu đồ và báo cáo kết luận cho tuần 8. Ghi định dạng, đơn vị và cách làm tròn sẽ dùng trong báo cáo cuối.

**Đầu ra đạt yêu cầu** · `ket_luan_va_han_che.md` trích đúng số liệu từ các tệp xuất. Notebook đã chạy từ đầu và mục bàn giao chỉ rõ tệp dùng cho từng phần của báo cáo tuần 8.

## Nghiệm thu

- [x] Cả ba phương pháp có đúng 2.021 dự đoán trên cùng mã test và dùng cấu hình đã chốt trước khi chấm.
- [x] MAE, RMSE, R² và phần dư được đối chiếu với tệp dự đoán. Nhóm giá dựa trên phân vị train và nhóm dưới 30 tin được đánh dấu.
- [x] Hai hình và các ví dụ rà sai số ghi đủ đơn vị, cỡ mẫu hoặc mã tình huống để truy vết.
- [x] Báo cáo trả lời ba câu hỏi nghiên cứu và liên kết đến dữ liệu, notebook, bảng và biểu đồ làm căn cứ.
