# Bàn giao đặc trưng cho huấn luyện mô hình

## Phiên bản và tái lập

- Phiên bản dữ liệu: `DS111-W02-v1`; notebook: [`ky_thuat_dac_trung.ipynb`](../notebooks/ky_thuat_dac_trung.ipynb).
- Đầu vào train: 8.098 dòng, 7.774 nhóm; Kaggle 4.120 dòng/3.796 nhóm, Phongtro123 3.978 dòng/3.978 nhóm.
- Mọi `record_id` train nối một-một được với đúng một `price_vnd` và `group_id`; không có nhóm train giao với test.
- SHA-256 `rentals_clean.csv`: `045acbd1327fe1e67ae2c415ad477f18ff3ce1525df9d496f71174e20acc898c`.
- SHA-256 `split.csv`: `47666b694a7f4d246eca372fd94c8aad1b844272f29fbe954b36c0ed217e8853`.
- SHA-256 `features_train.csv`: `e86cfdd1ba998db0ac4e264cb0e86a4b41b3f76aedac87bbd1acd2a7cb6794ee`.
- Môi trường kiểm tra: Python 3.14.5, pandas 3.1.2, NumPy 2.5.5, scikit-learn 1.9.1. Các thư viện `pandas` và `scikit-learn` đã có trong `requirements.txt`.

## Schema và quy tắc

- [`features_train.csv`](../data/processed/features_train.csv): 8.098 dòng, đúng thứ tự train trong `split.csv`, `record_id` duy nhất và chỉ có `record_id, area_m2, district`.
- `record_id` là khóa nối/đối soát, không phải đầu vào mô hình. `price_vnd` là nhãn riêng theo VND/tháng; `group_id` là khóa chia fold.
- Kiểu đã đọc khi nghiệm thu: `record_id=string`, `area_m2=float64`, `district=string`. Ô thiếu: `record_id`: 0, `area_m2`: 0, `district`: 0.
- `area_m2` bắt buộc hữu hạn và > 0; sai định dạng, thiếu, vô hạn, 0 hoặc âm đều báo lỗi. `district` thiếu/chuỗi rỗng được chuẩn thành thiếu và được điền `__UNKNOWN__` trong pipeline.
- Giá, giá/m², `source`, `group_id`, `cluster_id`, mã dòng và cờ rà soát không đi vào ma trận đặc trưng. Không dùng `split=test` để fit.

## Pipeline và kiểm thử

- Gọi `make_model_pipeline(estimator)` mới cho từng fold. `StandardScaler` cho diện tích, điền hạng mục thiếu khu vực bằng `__UNKNOWN__`, one-hot `district` với `handle_unknown='ignore'`.
- Mọi bước học từ dữ liệu phải fit trong pipeline trên phần huấn luyện của fold; không fit trước khi chia fold. Khu vực chưa thấy được bỏ qua an toàn, không làm thay đổi thứ tự dòng.
- Đã kiểm thử dữ liệu giả cho đầu vào thiếu giá/metadata, diện tích lỗi, khu vực thiếu/mới, ngày thiếu/sai, dự đoán hữu hạn và thứ tự đầu ra. Các ca kiểm xác minh cách tiền xử lý và dự đoán trên dữ liệu giả.

## Quy trình huấn luyện và kiểm định chéo

1. Nối `price_vnd` và `group_id` vào bảng đặc trưng bằng `record_id`, kiểm nối `one_to_one`; chỉ dùng các dòng train.
2. Tạo một danh sách 5 fold bằng `GroupKFold(n_splits=5)` trên 8.098 dòng train với `group_id`; lưu vào `data/processed/train_folds.csv` để mọi phương pháp dùng cùng fold. Xác nhận không có nhóm giao giữa phần huấn luyện và validation mỗi fold.
3. Mỗi fold: mô hình cơ sở dự đoán trung vị `price_vnd` theo `district` từ phần train fold, và trung vị toàn phần train fold cho khu vực chưa gặp. So sánh Ridge và Random Forest trên cùng fold; tạo pipeline mới và fit tiền xử lý chỉ trên phần train fold.
4. Chọn theo MAE trên giá VND/tháng; ghi thêm RMSE/R² nếu phù hợp và độ lệch giữa các fold. Thử `posted_year`/`posted_month` hoặc tiện nghi chỉ trên tập con có dữ liệu, với cùng fold được lọc theo phạm vi và bộ tối thiểu đối chứng trên cùng tập con.
5. Giữ test riêng cho đánh giá cuối. Chọn đặc trưng, tham số và mô hình trên tập train.

## Đầu ra liên quan

- [Danh sách đặc trưng](danh_sach_dac_trung.csv)
- [Bảng kiểm đặc trưng và tiền xử lý](kiem_tra_dac_trung.csv)
- [Mã tạo đặc trưng và pipeline](../scripts/build_features.py)
- [Từ điển dữ liệu](tu_dien_du_lieu.csv)
