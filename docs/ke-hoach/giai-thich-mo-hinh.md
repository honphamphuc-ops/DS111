# Tuần 6 · Giải thích mô hình dự đoán giá thuê

[Kế hoạch các giai đoạn](./) · [Tuần 5 · Xây dựng và so sánh mô hình](xay-dung-va-so-sanh-mo-hinh.md) · [Tuần 7 · Đánh giá cuối](danh-gia-va-ket-luan.md)

**Mục tiêu** · Đo mức thay đổi sai số khi xáo trộn từng đặc trưng của mô hình đã chọn và minh họa 2–3 dự đoán ở các khu vực hoặc khoảng diện tích khác nhau. Tất cả số liệu tuần 6 lấy từ các fold bên trong 8.098 tin train của `DS111-W02-v1`. Tập test 2.021 tin được dành cho tuần 7. [Hồ sơ phiên bản](../../reports/phien_ban_du_lieu.md)

**Điều kiện bắt đầu** · Tuần 5 đã chốt `reports/lua_chon_mo_hinh.md`, `data/processed/models/model_config.json`, `data/processed/train_folds.csv` và `data/processed/cv_predictions.csv`. Dùng thêm bảng đặc trưng, nhãn trong dữ liệu sạch và mã tạo pipeline. Đường dẫn trong các bước tính từ gốc dự án. [Danh sách đặc trưng](../../reports/danh_sach_dac_trung.csv) · [Bàn giao tuần 4](../../reports/ban_giao_dac_trung.md) · [Mã pipeline](../../scripts/build_features.py)

**Kết quả ngày 1–2** · Đã tái tạo Random Forest theo 5 fold, đối chiếu dự đoán tuần 5 và xuất kết quả hoán vị hai đặc trưng. [Báo cáo ngày 1–2](../../reports/tai_tao_mo_hinh_va_do_do_quan_trong.md) · [Notebook](../../notebooks/giai_thich_mo_hinh.ipynb)

**Kết quả ngày 3–5** · Đã tổng hợp qua 5 fold, vẽ biểu đồ, kiểm ba ví dụ ẩn danh và bàn giao cho tuần 7. [Báo cáo giải thích mô hình](../../reports/giai_thich_mo_hinh.md)

[Tổng kết tuần 6](../../reports/tong_ket_giai_thich_mo_hinh.md)

## Lịch thực hiện

| Ngày | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| 1 · Khôi phục mô hình theo fold | Cấu hình, bảng fold, đặc trưng, giá thật và dự đoán CV tuần 5 | Kiểm đầu vào rồi khớp lại mô hình đã chọn trên phần huấn luyện của từng fold. Đối chiếu dự đoán validation với tuần 5. | Khung `notebooks/giai_thich_mo_hinh.ipynb` và bảng đối chiếu MAE theo fold trong notebook. |
| 2 · Đo độ quan trọng | Mô hình từng fold và validation tương ứng | Hoán vị từng cột đầu vào, tính mức tăng MAE theo mỗi lần lặp. | `reports/do_quan_trong_dac_trung.csv` và phép tính trong notebook. |
| 3 · Tổng hợp và vẽ | Bảng độ quan trọng theo fold | Tổng hợp trung bình và độ dao động, kiểm tính nhất quán giữa các fold và vẽ biểu đồ. | `reports/figures/do_quan_trong_dac_trung.png` và nhận xét trong notebook. |
| 4 · Minh họa dự đoán | Mô hình từng fold, các tin validation và phạm vi đặc trưng | Chọn 2–3 tin, ghi dự đoán gốc, rồi thay một biến trong kịch bản hợp lý. | Bảng ví dụ ẩn danh để đưa vào `reports/giai_thich_mo_hinh.md`. |
| 5 · Đối soát và bàn giao | Notebook, bảng độ quan trọng, hình và ví dụ | Chạy lại, kiểm mẫu số và số liệu, viết diễn giải và bàn giao tuần 7. | Notebook đã chạy, `reports/giai_thich_mo_hinh.md` hoàn chỉnh, các liên kết đầu ra. |

## Ngày 1 · Khôi phục mô hình cho từng fold

1. Đọc tên mô hình chính, tham số, thứ tự đặc trưng, seed và phiên bản thư viện từ hồ sơ tuần 5. Đối chiếu SHA-256 của bảng fold và dữ liệu đầu vào. Nối `record_id` một-một với bảng đặc trưng và giá thật. Kiểm đủ mã train và số nhóm giao giữa huấn luyện và validation bằng 0 ở từng fold.
2. Tạo lại 5 mô hình tương ứng với 5 fold bằng cấu hình đã chốt. Với Ridge hoặc Random Forest, dùng một pipeline mới cho từng fold và khớp trên phần huấn luyện của fold. Nếu phương pháp chính là trung vị khu vực, tính lại bảng trung vị từ phần huấn luyện của fold và dùng trung vị cùng phần dữ liệu làm giá dự phòng khi cần. Các tệp đã khớp trên toàn train được dùng cho đánh giá tuần 7.
3. Dự đoán validation theo `record_id`, đối chiếu với `cv_predictions.csv` và chấm lại MAE theo VND/tháng. Nếu số liệu lệch, rà phiên bản dữ liệu, fold, tham số, trường đầu vào và quy tắc chuyển thang mục tiêu trước khi chạy hoán vị. Chốt số tin validation, số nhóm và MAE gốc từng fold trong notebook.

**Đầu ra đạt yêu cầu** · Notebook ghi đủ 5 fold, cỡ mẫu và MAE gốc có thể đối chiếu về tuần 5. Tổng số tin validation qua 5 fold là 8.098.

## Ngày 2 · Đo độ quan trọng bằng hoán vị

1. Với từng fold, đo MAE gốc trên validation. Xáo trộn lần lượt `area_m2` và `district` ngay trên bảng cột đầu vào của mô hình trước bước one-hot. Mỗi lần giữ nguyên giá thật, dòng validation và các cột còn lại. Dự đoán lại bằng mô hình đã khớp của fold.
2. Lặp 10 lần cho mỗi cột trong mỗi fold. Dùng seed gốc `42` và ghi seed thực tế theo quy tắc `42 + fold`. Tính `ΔMAE = MAE_sau_hoan_vi - MAE_goc` theo VND/tháng. Giữ giá trị âm nếu xuất hiện để phản ánh kết quả đo. Nếu dùng `permutation_importance` với `neg_mean_absolute_error`, đối chiếu một lần lặp với phép trừ MAE trực tiếp để kiểm dấu.
3. Lưu mức tăng MAE trung bình và độ lệch chuẩn giữa các lần hoán vị theo từng fold. Ghi số tin, số nhóm, số lần lặp và MAE gốc để truy vết. Giữ kết quả từng lần lặp trong notebook để kiểm lại phép tổng hợp.

**Đầu ra đạt yêu cầu** · `do_quan_trong_dac_trung.csv` có `model`, `fold`, `feature`, `n_validation`, `n_groups`, `n_repeats`, `seed`, `baseline_mae_vnd`, `mean_delta_mae_vnd`, `sd_delta_mae_vnd`. Với hai cột dự kiến và năm fold, bảng có 10 dòng.

## Ngày 3 · Tổng hợp và diễn giải biểu đồ

1. Lấy trung bình của năm giá trị `mean_delta_mae_vnd` cho mỗi đặc trưng, dùng trọng số bằng nhau giữa các fold. Tính độ lệch chuẩn mẫu giữa các fold. Trong báo cáo, phân biệt độ dao động giữa các lần hoán vị trong một fold và độ dao động giữa các fold.
2. Vẽ biểu đồ thanh có vạch 0, trục tăng MAE theo VND/tháng hoặc nghìn đồng/tháng, và thanh sai số thể hiện độ lệch chuẩn giữa các fold. Ghi tên mô hình, số fold và số lần lặp. Đối chiếu thứ tự và chiều dài thanh với bảng CSV. Ghi rõ nếu thứ hạng thay đổi theo fold hoặc một đặc trưng có mức tăng gần 0.
3. Diễn giải mức tăng MAE như mức độ mô hình dựa vào đặc trưng trong dữ liệu validation. Khu vực và diện tích có thể đi cùng nhau trong mẫu, nên hoán vị có thể tạo tổ hợp hiếm. Các fold đã được dùng để chọn cấu hình tuần 5. Kết quả ngày 3 mô tả hành vi của cấu hình đó, còn đánh giá sai số cuối diễn ra ở tuần 7.

**Đầu ra đạt yêu cầu** · `do_quan_trong_dac_trung.png` đọc được, có cỡ mẫu, đơn vị và chú thích thanh sai số. Nhận xét trích ít nhất một số liệu cụ thể từ bảng CSV hoặc phần tổng hợp trong notebook.

## Ngày 4 · Giải thích 2–3 dự đoán cụ thể

1. Chọn tối thiểu hai tin validation có diện tích hoặc khu vực khác nhau. Có thể dùng ba tin gần các phân vị 25%, 50% và 75% của diện tích để làm ví dụ. Ghi quy tắc chọn và fold trong notebook. Dùng biệt danh A, B, C trong báo cáo và chỉ hiển thị thông tin cần thiết như khu vực cấp quận/huyện, diện tích và giá rao.
2. Dùng mô hình đã khớp cho fold tương ứng để tính dự đoán gốc. Ghi giá rao, dự đoán gốc và phần dư `actual_vnd - predicted_vnd`. Phần dư dương biểu thị dự đoán thấp hơn giá rao.
3. Tạo phiên bản ví dụ thay đúng một cột. Có thể tăng diện tích 5 m² nếu giá trị mới còn trong phạm vi diện tích của khu vực ở phần huấn luyện của fold. Có thể đổi khu vực sang nơi từng có diện tích tương tự. Ghi giá trị gốc, giá trị thử, dự đoán mới và `Δdự đoán = dự đoán mới - dự đoán gốc`. Nếu mô hình trung vị được chọn, giữ cả ví dụ thay đổi diện tích có chênh lệch bằng 0 khi kết quả kiểm tra xác nhận điều đó.
4. Viết nhận xét theo từng kịch bản. Mức chênh minh họa phản ứng của mô hình khi đổi một đầu vào. Kịch bản giả định chỉ có dự đoán mới vì giá rao thực thuộc tin gốc.

**Đầu ra đạt yêu cầu** · Bảng trong `giai_thich_mo_hinh.md` có ít nhất hai ví dụ, mỗi ví dụ ghi fold, đặc trưng gốc, giá rao, dự đoán gốc, đầu vào thay đổi, dự đoán mới và chênh lệch theo VND/tháng.

## Ngày 5 · Kiểm tra và bàn giao tuần 7

1. Chạy lại notebook theo thứ tự với cấu hình và seed đã ghi. Kiểm số tin, số nhóm, số lần lặp, định dạng CSV, đơn vị trên hình và các phép trừ trong bảng ví dụ. Đối chiếu ít nhất một dòng độ quan trọng với các MAE đã lưu trong notebook.
2. Hoàn thiện `giai_thich_mo_hinh.md` với cấu hình được giải thích, phương pháp, cỡ mẫu, biểu đồ, ví dụ và giới hạn. Liên kết lại nguồn số liệu cho mỗi nhận xét chính. Khi nêu hai giai đoạn Kaggle và Phongtro123, ghi rõ kết quả mô tả các mẫu đã thu và hành vi dự đoán, cùng giới hạn của giá rao và độ phủ tiện nghi.
3. Bàn giao cho tuần 7 mô hình chính và các mô hình đối chứng đã lưu từ tuần 5, kèm báo cáo giải thích và cột đầu vào đã chốt. Tuần 7 dùng chính những cấu hình này để tính MAE, RMSE, R² trên tập test và phân tích sai số.

## Nghiệm thu

- [x] Độ quan trọng được đo trên validation của mô hình từng fold, ở mức cột đầu vào trước mã hóa.
- [x] Bảng và hình thống nhất về dấu, đơn vị, số fold và cách tính độ dao động.
- [x] Có ít nhất hai ví dụ ẩn danh, có thể truy về fold và tái lập mức thay đổi dự đoán.
- [x] Báo cáo dẫn được về bảng hoặc notebook và mô tả giới hạn của phép hoán vị, ví dụ giả định và dữ liệu tin đăng.
