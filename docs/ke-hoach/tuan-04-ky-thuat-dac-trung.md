# Tuần 4 · Kỹ thuật đặc trưng

[Kế hoạch 8 tuần](../ke-hoach-8-tuan.md) · [Tuần 3 · Phân tích khám phá](tuan-03-phan-tich-kham-pha.md) · [Hồ sơ phiên bản dữ liệu](../../reports/phien_ban_du_lieu.md)

**Kết quả cuối tuần** · Chuẩn bị bảng đặc trưng cho 8.098 dòng train, mã tạo đặc trưng có thể dùng lại và cấu hình tiền xử lý cho tuần 5. Nhãn dự đoán là `price_vnd`, tính bằng VND/tháng. Lịch dùng ngày 1–5 và các đường dẫn tính từ gốc dự án.

**Điều kiện bắt đầu** · Có bảng độ phủ và nhận xét EDA của tuần 3, bộ `rentals_clean.csv` và `split.csv` thuộc phiên bản `DS111-W02-v1`. Dùng cùng các mã `split=train` ở mọi bước. Tập test giữ riêng đến tuần 7.

## Tiến độ theo giai đoạn

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Chốt đặc trưng và nhãn | `reports/nhan_xet_eda.md`, `reports/eda_chat_luong.csv`, từ điển dữ liệu | Chọn bộ đặc trưng dùng chung, xác định biến thử theo nguồn và cột dẫn đến rò rỉ mục tiêu. | **Hoàn thành:** `reports/danh_sach_dac_trung.csv` và `notebooks/04_dac_trung.ipynb`. |
| Ngày 2 · Rà dữ liệu tiện nghi | Tập train, `reports/eda_tien_nghi.csv`, tiêu đề Kaggle nếu cần tra cứu | Kiểm các giá trị `_mention`, quy ước dữ liệu thiếu và ca phủ định. Chốt cách dùng tiện nghi ở từng nguồn. | **Hoàn thành:** `reports/kiem_tra_dac_trung.csv` ghi độ phủ, ca kiểm và giới hạn văn bản checkpoint. |
| Ngày 3 · Viết mã tạo đặc trưng | Danh sách cột đã chốt, tập train | Viết phép biến đổi xác định, kiểm giá trị nhập và xuất bảng đặc trưng train. | **Hoàn thành:** `scripts/build_features.py`, `data/processed/features_train.csv` (8.098 dòng). |
| Ngày 4 · Chuẩn bị pipeline | Mã tạo đặc trưng, schema đầu vào mô hình và dữ liệu giả kiểm thử | Định nghĩa tiền xử lý, kiểm các ca khu vực mới, trường thiếu và đầu vào dự đoán. | **Hoàn thành:** pipeline theo fold trong `scripts/build_features.py`, kết quả kiểm trong notebook và `reports/kiem_tra_dac_trung.csv`. |
| Ngày 5 · Kiểm tra và bàn giao | Notebook, bảng đặc trưng, danh sách cột và tệp chia tập | Kiểm tính tái lập, đối soát định danh và chốt cấu hình để tuần 5 dùng cùng tập train, nhóm và đơn vị đánh giá. | **Hoàn thành:** notebook đã chạy, `reports/ban_giao_dac_trung.md` và `reports/tong_ket_tuan_04.md`. |

## Ngày 1 · Chốt đặc trưng nào được đưa vào mô hình

Đọc kết luận EDA và lập danh sách cho từng cột. Phân biệt dữ liệu dùng chung của hai nguồn và biến chỉ thích hợp cho thử nghiệm phụ. Dùng `area_m2` và `district` làm bộ đầu vào tối thiểu dự kiến. Mốc trung vị theo khu vực ở tuần 5 dùng `district` để xây dựng dự đoán cơ sở.

| Trường hoặc nhóm trường | Cách dùng dự kiến | Cách kiểm tra |
| --- | --- | --- |
| `area_m2` | Đặc trưng số chính, đơn vị m². | Giá trị hữu hạn và dương. Kiểm cảnh báo khi nhập sai định dạng. |
| `district` | Đặc trưng phân loại chính, theo nhãn chuẩn hóa tuần 2. | Giữ phân biệt nhãn Thủ Đức đang dùng. Xử lý giá trị thiếu hoặc khu vực mới bằng quy tắc rõ ràng. |
| `posted_at` | Có thể thử tạo năm hoặc tháng đăng nếu thông tin này có sẵn lúc dự đoán. | Kiểm độ phủ và ghi khác biệt dải thời gian giữa hai nguồn. So với bộ tối thiểu trên cùng fold ở tuần 5. |
| `ward` và `_mention` | Thử theo nguồn nếu dữ liệu đủ. Phường có sẵn chủ yếu ở Kaggle, còn dấu hiệu tiện nghi hiện được ghi từ Phongtro123. | Ghi số tin có thông tin, số chưa rõ và phạm vi nguồn. So sánh tiện nghi trên cùng tập con khi dùng ở tuần 5. |
| `source`, `record_id`, `group_id` | Phục vụ đối soát nguồn, nối dữ liệu và chia fold. | Danh sách cột đưa vào mô hình chỉ chứa các đặc trưng đã chọn. |
| `price_vnd`, `price_raw`, `price_per_m2`, `needs_range_review` nếu xuất hiện | Dùng giá chuẩn làm nhãn; các trường giá dẫn xuất và cờ dựa trên giá dành cho rà soát hoặc phân tích. | Kiểm danh sách cột trước khi xuất đặc trưng và trước khi fit pipeline. |

**Đầu ra đạt yêu cầu** · `danh_sach_dac_trung.csv` ghi `feature`, `source`, `type`, `missing_rule`, `used_in_model`, `reason`, `available_at_prediction`. Ghi rõ đặc trưng chính và thử nghiệm phụ. Giữ mục tiêu `price_vnd` trong dữ liệu sạch để nối riêng ở tuần 5.

## Ngày 2 · Rà cách biểu diễn tiện nghi

1. Đếm giá trị `mentioned`, giá trị trống và tỷ lệ theo từng nguồn. Mô tả rõ `mentioned` là có từ khóa, còn ô trống là chưa biết. Giữ nguyên mức độ chắc chắn đó khi chuyển cột.
2. Chọn các mẫu train có thông tin, thiếu thông tin và nghi phủ định. Với Kaggle, tra tiêu đề theo `source_row` khi cần thử quy tắc văn bản. Với Phongtro123, tệp hiện có lưu dấu hiệu đã trích từ thẻ danh sách. Ghi giới hạn đối chiếu ngữ cảnh phủ định vì checkpoint thiếu văn bản gốc.
3. Nếu thử một bộ trích từ tiêu đề, kiểm bằng các ví dụ như “có máy lạnh”, “không có máy lạnh” và chuỗi rỗng. Giữ nhãn “xác nhận không có” cho trường hợp đọc được phủ định rõ ràng. Với cột `_mention` hiện có, giữ hai trạng thái “có nhắc” và “chưa rõ”.

**Đầu ra đạt yêu cầu** · `kiem_tra_dac_trung.csv` ghi `check`, `source`, `feature`, `case_type`, `n_checked`, `result`, `note`. Ghi đủ căn cứ để quyết định dùng biến tiện nghi trong phân tích theo nguồn hay giữ cho thử nghiệm sau.

## Ngày 3 · Tạo bảng đặc trưng từ tập train

1. Viết hàm trong `scripts/build_features.py` nhận bảng đã chuẩn hóa, kiểm schema và trả về các cột đặc trưng được chọn. Giữ phép biến đổi xác định như ép kiểu diện tích, chuẩn tên nhóm và tách năm hoặc tháng từ ngày đăng trong hàm này.
2. Lấy đúng mã train theo `split.csv` rồi áp dụng phép biến đổi. Xuất `features_train.csv` có `record_id` để nối và các cột của bộ đặc trưng chính. Ghi vai trò của `record_id` là khóa khi đọc bảng. Với biến thử nghiệm theo nguồn, ghi cách tạo và điều kiện dùng trong cấu hình.
3. Kiểm cột đầu vào về diện tích, khu vực và giá trị không hợp lệ. Kiểm rằng hàm vẫn tạo đặc trưng khi dữ liệu dự đoán thiếu cột giá và định danh nội bộ. Trường nào thực sự bắt buộc được ghi ngay tại schema của hàm.

**Đầu ra đạt yêu cầu** · `features_train.csv` có đúng 8.098 `record_id` duy nhất của tập train phiên bản `DS111-W02-v1`. Danh sách cột đầu vào khớp với từ điển đặc trưng. Giá rao, giá/m², nguồn và khóa nội bộ ngoài `record_id` nằm ở bảng phục vụ nối và đánh giá.

## Ngày 4 · Chuẩn bị pipeline và kiểm thử

1. Định nghĩa `ColumnTransformer` và `Pipeline` ở dạng có thể tạo mới theo từng fold. Mã hóa `district` bằng one-hot với xử lý nhóm mới. Quy định nhóm “chưa rõ” cho biến phân loại thiếu. Có thể chuẩn hóa biến số cho Ridge theo cấu hình mô hình.
2. Đặt các bước cần học từ dữ liệu, như điền trung vị, chuẩn hóa số hoặc học danh mục one-hot, trong pipeline. Tuần 5 fit pipeline trên phần huấn luyện của từng fold và dùng phần validation để đánh giá.
3. Chạy ca kiểm bằng dữ liệu giả, gồm diện tích hợp lệ, diện tích sai, khu vực mới, giá trị thiếu và đầu vào dự đoán thiếu giá. Kiểm pipeline giữ thứ tự các dòng, xử lý khu vực mới đúng quy ước và cho ra kết quả hữu hạn trong ca hợp lệ.

**Đầu ra đạt yêu cầu** · Notebook ghi cấu hình tiền xử lý, bước nào được fit trong fold, và kết quả các ca kiểm. Chốt thư viện cần cho phần triển khai, gồm `pandas` và `scikit-learn` theo môi trường dự án.

## Ngày 5 · Kiểm tra và bàn giao sang tuần 5

1. Chạy notebook từ đầu và đối chiếu tập mã trong `features_train.csv` với `split.csv`. Kiểm mỗi mã nối đúng một dòng có `price_vnd` và `group_id` trong dữ liệu tuần 2.
2. Kiểm cột, kiểu, số ô thiếu và quy tắc xử lý khu vực lạ. Lưu cấu hình đặc trưng, phiên bản dữ liệu và kết quả kiểm trong `reports/ban_giao_dac_trung.md`.
3. Ghi lại cách tuần 5 dùng cùng một danh sách fold theo `group_id` để so sánh trung vị khu vực, Ridge và Random Forest. Đánh giá sai số bằng VND/tháng. Các thử nghiệm thời gian và tiện nghi dùng cùng phạm vi dữ liệu khi so với bộ tối thiểu.

## Nghiệm thu

- [ ] Bảng đặc trưng nối một-một với đủ mã train của phiên bản dữ liệu đã chốt.
- [ ] Các cột giá, dẫn xuất từ giá, mã dòng và nhóm đều được kiểm trước khi đưa vào mô hình.
- [ ] Mã tạo đặc trưng xử lý đúng các ca thiếu, khu vực mới và đầu vào dự đoán thiếu giá.
- [ ] Tuần 5 nhận bảng đặc trưng, danh sách cột, quy tắc tiền xử lý theo fold và đơn vị đánh giá. [Kế hoạch tuần 5](tuan-05-xay-dung-va-so-sanh-mo-hinh.md)
