# Tuần 3 · Phân tích khám phá và trực quan hóa

[Kế hoạch các giai đoạn](./) · [Tổng kết tuần 2](../../reports/tong_ket_lam_sach_du_lieu.md) · [Tuần 4 · Kỹ thuật đặc trưng](ky-thuat-dac-trung.md)

**Kết quả cuối tuần** · Mô tả phân bố giá thuê rao, so sánh giá giữa các khu vực, xem mối liên hệ giữa diện tích và giá, rồi ghi bằng chứng để chọn đặc trưng cho tuần 4. Lịch dưới đây dùng ngày 1–5 và các đường dẫn tính từ gốc dự án.

**Dữ liệu làm việc** · Phiên bản `DS111-W02-v1` có 8.098 dòng train, gồm 4.120 Kaggle và 3.978 Phongtro123. Dùng các mã `split=train` từ `split.csv` để lấy dữ liệu từ `rentals_clean.csv`. Tập test được dành cho đánh giá cuối tuần 7. [Hồ sơ phiên bản](../../reports/phien_ban_du_lieu.md)

**Kết quả ngày 1–2** · Đã đối chiếu 8.098 mã train và xuất các bảng chất lượng dữ liệu, thống kê mô tả, năm đăng và biểu đồ giá theo nguồn. [Báo cáo ngày 1–2](../../reports/kiem_tra_train_va_phan_bo_gia.md) · [Notebook EDA](../../notebooks/phan_tich_kham_pha.ipynb)

**Kết quả ngày 3–4** · Đã phân tích giá theo khu vực, quan hệ giữa diện tích và giá, cùng độ phủ từ khóa tiện nghi. [Báo cáo ngày 3–4 và các tệp kết quả](../../reports/gia_theo_khu_vuc_dien_tich_va_tien_nghi.md)

**Kết quả ngày 5** · Đã chạy lại notebook, đối soát 7 bảng và 4 biểu đồ, chốt nhận xét và bàn giao danh sách đặc trưng đề xuất. [Tổng kết tuần 3](../../reports/tong_ket_phan_tich_kham_pha.md) · [Nhận xét EDA và cách tái lập](../../reports/nhan_xet_eda.md)

## Tiến độ theo giai đoạn

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Kiểm tra tập phân tích | `data/processed/rentals_clean.csv`, `data/processed/split.csv`, từ điển cột | Lấy đúng tập train, kiểm khóa, đơn vị và tỷ lệ thiếu theo nguồn. | `notebooks/phan_tich_kham_pha.ipynb` phần nhập dữ liệu và `reports/eda_chat_luong.csv`. |
| Ngày 2 · Phân bố giá và thời gian | Tập train đã đối soát | Tính phân vị giá, diện tích, giá/m². Xem phân bố giá và phạm vi ngày theo từng nguồn. | `reports/eda_tong_quan.csv`, `reports/eda_theo_nam.csv`, `reports/figures/gia_phan_bo.png`. |
| Ngày 3 · Giá theo khu vực | Tập train có `district`, `price_vnd`, `area_m2` | Tính trung vị giá và giá/m² theo nguồn, khu vực. Đánh dấu nhóm ít tin. | `reports/eda_theo_khu_vuc.csv`, `reports/figures/gia_theo_khu_vuc.png`. |
| Ngày 4 · Diện tích, giá và tiện nghi | Tập train và các cột `_mention` | Vẽ diện tích–giá, giá/m² theo nhóm diện tích, tính tương quan Spearman và mô tả độ phủ tiện nghi. | `reports/eda_quan_he.csv`, `reports/eda_tien_nghi.csv`, `reports/figures/gia_theo_dien_tich.png` và `reports/figures/gia_m2_theo_nhom_dien_tich.png`. |
| Ngày 5 · Đối soát và bàn giao | Các bảng, biểu đồ và nhận xét đã viết | Kiểm số liệu, ghi hạn chế của hai nguồn, chọn đặc trưng khả thi và chạy lại notebook. | `reports/nhan_xet_eda.md` và `notebooks/phan_tich_kham_pha.ipynb` đã chạy theo thứ tự. |

## Ngày 1 · Tạo và xác minh mẫu phân tích

1. Đọc `record_id` dưới dạng chuỗi. Lọc `split=train` trong bảng chia tập trước, rồi nối các mã này với dữ liệu sạch bằng phép nối một-một theo `record_id`. Kiểm đủ 8.098 mã duy nhất nếu vẫn dùng phiên bản `DS111-W02-v1`.
2. Kiểm giá và diện tích hữu hạn, dương. Đếm số dòng và số nhóm theo `source`. Ghi tỷ lệ thiếu của `posted_at`, `ward` và từng cột `_mention` theo nguồn. Ô tiện nghi trống là chưa biết.
3. Giữ `record_id`, `group_id`, `source`, giá và địa bàn trong notebook để kiểm truy vết. Các báo cáo và biểu đồ xuất từ số liệu tổng hợp.

**Đầu ra đạt yêu cầu** · `eda_chat_luong.csv` có `source`, `column`, `n`, `n_missing`, `missing_rate`. Tổng theo nguồn đối soát được về tập train và các biến tiêu dùng đúng đơn vị.

## Ngày 2 · Mô tả giá, diện tích và thời gian

1. Tạo `price_per_m2 = price_vnd / area_m2` trong notebook, đơn vị VND/m²/tháng. Tính theo từng dòng rồi lấy trung vị theo nhóm.
2. Với giá, diện tích và giá/m², tính số quan sát, trung vị, trung bình, phân vị 25% và 75% theo từng nguồn. Nếu thêm hàng tổng hợp, ghi rõ nó gộp hai nguồn và hai giai đoạn.
3. Lập bảng số tin và trung vị giá theo `source` và năm đăng. Đếm ngày thiếu trong nhóm `unknown` và ghi số quan sát dùng làm mẫu số. Dùng histogram hoặc boxplot có cùng thang đo giữa hai nguồn. Chênh lệch giữa hai nguồn được diễn giải cùng với khác biệt thời kỳ và cách chọn tin.

**Đầu ra đạt yêu cầu** · `eda_tong_quan.csv` có `source`, `metric`, `unit`, `n`, `median`, `mean`, `p25`, `p75`. `eda_theo_nam.csv` có `source`, `posted_year`, `n`, `median_price_vnd`. Biểu đồ giá có đơn vị và số tin.

## Ngày 3 · So sánh theo khu vực

1. Nhóm theo `source` và `district` để tính số tin, số `group_id`, trung vị giá, trung vị giá/m² và phân vị 25% và 75% của giá. Giữ riêng nhãn Quận Thủ Đức lịch sử và nhãn Thủ Đức của Phongtro123 theo quy ước tuần 2.
2. Gắn cờ nhóm dưới 30 tin để người đọc nhận ra nhóm có cỡ mẫu nhỏ. Ngưỡng này dùng cho chú thích và xếp hạng biểu đồ. Các nhóm ít tin vẫn có dòng trong bảng thống kê.
3. Vẽ biểu đồ giá trung vị theo khu vực, tách khung theo nguồn và ghi `n`. Kiểm thủ công vài hàng bằng cách lọc lại chính các nhóm đã vẽ.

**Đầu ra đạt yêu cầu** · `eda_theo_khu_vuc.csv` có `source`, `district`, `n`, `n_groups`, `median_price_vnd`, `median_price_per_m2`, `p25_price_vnd`, `p75_price_vnd`, `low_n`. Tổng `n` của mỗi nguồn khớp ngày 1.

## Ngày 4 · Kiểm tra mối liên hệ và độ phủ tiện nghi

1. Vẽ scatter diện tích–giá theo nguồn. Nếu cần giảm số điểm trên hình, ghi cách lấy mẫu và số điểm hiển thị. Các thống kê vẫn tính trên toàn bộ tập train tương ứng.
2. Tạo các nhóm diện tích tham chiếu `[8, 15)`, `[15, 25)`, `[25, 40)` và `[40, 80]` m². Ghi cỡ mẫu và trung vị giá/m² của từng nhóm. Thống kê các giá trị ngoài khoảng nếu phát hiện trong phiên bản dữ liệu đang dùng.
3. Tính Spearman giữa diện tích và giá theo từng nguồn. Nếu tính thêm tương quan với giá/m², ghi rằng diện tích cũng xuất hiện ở mẫu số. Dùng các hệ số để mô tả quan hệ trong mẫu. Nếu thực hiện kiểm định suy luận, ghi rõ cách xử lý các dòng cùng `group_id` và điều kiện dùng kiểm định.
4. Đếm số tin Phongtro123 có nhắc từng tiện nghi. Với Kaggle, ghi tình trạng thiếu cột tiện nghi ở bộ chuẩn hóa. Nếu vẽ so sánh, dùng nhãn “có nhắc” và “chưa có thông tin”.

**Đầu ra đạt yêu cầu** · `eda_quan_he.csv` ghi nguồn, cặp biến, phương pháp, hệ số và số quan sát. `eda_tien_nghi.csv` ghi nguồn, trường, số tin được nhắc, số chưa rõ và tỷ lệ theo nguồn. Hai biểu đồ về diện tích ghi rõ đơn vị.

## Ngày 5 · Chốt nhận xét và chuyển giao

1. Viết nhận xét về phân bố giá, khác biệt theo khu vực và mối liên hệ với diện tích. Mỗi nhận xét kèm số liệu, nguồn, cỡ mẫu và đường dẫn đến bảng hoặc biểu đồ.
2. Ghi giới hạn về kỳ tính giá Kaggle, các năm thiếu ngày, khác biệt thời kỳ giữa hai nguồn và ý nghĩa của trường `_mention`. Đề xuất cho tuần 4 nhóm đặc trưng dùng chung và nhóm đặc trưng nên thử riêng.
3. Chạy notebook theo thứ tự từ dữ liệu tuần 2, đối chiếu số lượng, tên tệp và nhãn biểu đồ. Ghi phụ thuộc biểu đồ thực tế dùng vào hướng dẫn tái lập.

## Nghiệm thu

- [x] Notebook lấy đúng 8.098 dòng train của phiên bản đã chốt và đối soát được từng mã tin.
- [x] Các bảng nhóm ghi cỡ mẫu và đơn vị. Các hình chính được tạo từ bảng hoặc phép tính trong notebook.
- [x] Báo cáo có ít nhất ba nhận xét định lượng và ghi giới hạn diễn giải theo nguồn, thời kỳ và mức thiếu dữ liệu.
- [x] `reports/nhan_xet_eda.md` dùng số liệu từ `reports/eda_chat_luong.csv` để giải thích cột nào có thể dùng chung và cột nào nên thử theo nguồn. [Kế hoạch tuần 4](ky-thuat-dac-trung.md)
