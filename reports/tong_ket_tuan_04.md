# Tổng kết tuần 4 · Kỹ thuật đặc trưng

Tuần 4 hoàn thành chuẩn bị đặc trưng cho **8.098 tin train thuộc 7.774 nhóm** của phiên bản `DS111-W02-v1`. Tập test được giữ riêng. Nhãn mục tiêu là `price_vnd` theo VND/tháng. [Kế hoạch tuần 4](../docs/ke-hoach/tuan-04-ky-thuat-dac-trung.md) · [Notebook ngày 1–5](../notebooks/04_dac_trung.ipynb) · [Bàn giao tuần 5](ban_giao_dac_trung.md)

## Công việc đã hoàn thành

| Ngày | Kết quả | Tệp đối chiếu |
| --- | --- | --- |
| 1 | Chốt `area_m2` và `district` làm đặc trưng tối thiểu dùng chung; lập danh sách 35 trường gồm đặc trưng thử theo nguồn, metadata, nhãn và trường cần loại để tránh rò rỉ. | [Danh sách đặc trưng](danh_sach_dac_trung.csv) |
| 2 | Rà 10 trường `_mention` ở cả hai nguồn và kiểm ví dụ có/không/chuỗi rỗng. Ghi rõ ô trống là chưa rõ, không phải xác nhận không có. | [Bảng kiểm đặc trưng](kiem_tra_dac_trung.csv) |
| 3 | Tạo hàm kiểm schema và xây đặc trưng chính; xuất đúng 8.098 dòng train với `record_id`, `area_m2`, `district`. | [Mã tạo đặc trưng](../scripts/build_features.py) · [Bảng đặc trưng train](../data/processed/features_train.csv) |
| 4 | Tạo `ColumnTransformer`/`Pipeline` có chuẩn hóa diện tích, điền khu vực thiếu và one-hot bỏ qua khu vực mới; kiểm thử trên dữ liệu giả. | [Cấu hình và kiểm thử trong notebook](../notebooks/04_dac_trung.ipynb) · [Bảng kiểm](kiem_tra_dac_trung.csv) |
| 5 | Chạy notebook từ đầu, đối soát mỗi mã train với một nhãn và nhóm, kiểm schema/kiểu/thiếu/rò rỉ và ghi checksum bàn giao. | [Bàn giao tuần 5](ban_giao_dac_trung.md) |

## Quyết định đặc trưng

- **Đặc trưng chính:** `area_m2` (số, hữu hạn và dương) cùng `district` (phân loại, giữ quy ước nhãn chuẩn hóa tuần 2).
- **Nhãn:** `price_vnd` (VND/tháng), chỉ nối riêng để huấn luyện và chấm điểm, không nằm trong đầu vào.
- **Thử nghiệm phụ:** năm/tháng đăng nếu có tại thời điểm dự đoán; `ward` chỉ trên Kaggle; các dấu hiệu tiện nghi chỉ trên Phongtro123. So sánh từng thử nghiệm với bộ tối thiểu trên cùng fold và cùng tập con.
- **Loại khỏi ma trận mô hình:** giá gốc/giá dẫn xuất, `source`, ID tin, nhóm, cụm, trường truy vết và cờ rà soát.

## Kiểm tra dữ liệu tiện nghi và pipeline

Trong 3.978 tin Phongtro123, 1.625 tin có nhắc nội thất, 964 có nhắc gác lửng và 667 có nhắc máy lạnh; các ô trống vẫn là chưa rõ. Cả 4.120 tin Kaggle đều chưa có nhãn `_mention` chuẩn hóa. Tiêu đề Kaggle được rà theo `source_row`: có 182 tiêu đề chứa từ khóa “máy lạnh”; 3 tiêu đề có cụm “không gác” được ghi là trường hợp cần ngữ cảnh, không dùng để tự gán nhãn âm. **0/473 checkpoint Phongtro123 còn tiêu đề/mô tả/snippet**, nên không thể xác nhận phủ định ở nguồn này. [Bảng kiểm chi tiết](kiem_tra_dac_trung.csv)

Kiểm thử dữ liệu giả xác nhận diện tích không hợp lệ hoặc thiếu bị từ chối, khu vực thiếu được đưa về `__UNKNOWN__`, khu vực mới không làm lỗi one-hot, ngày sai/thiếu giữ trạng thái thiếu, và dự đoán giữ thứ tự hàng với kết quả hữu hạn. Pipeline chưa fit vào dữ liệu thuê thật.

## Nghiệm thu và bàn giao

- `features_train.csv` có 8.098 `record_id` duy nhất theo đúng thứ tự train; mỗi ID nối một-một tới `price_vnd` và `group_id`. Không có nhóm giao giữa train/test.
- Bảng đặc trưng có ba cột: `record_id` làm khóa nối, `area_m2` và `district` làm hai đầu vào. Không có ô thiếu trong các cột này.
- Dữ liệu sạch và chia tập khớp SHA-256 của phiên bản đã chốt; chi tiết checksum và thư viện được ghi trong [biên bản bàn giao](ban_giao_dac_trung.md).
- Đề xuất tuần 5 tạo cùng một danh sách 5 fold bằng `GroupKFold` theo `group_id`, rồi so sánh trung vị khu vực (khu vực mới dùng trung vị fold), Ridge và Random Forest trên cùng fold. Chỉ số chính là MAE theo VND/tháng; mọi tiền xử lý phải được fit lại trong phần huấn luyện của từng fold.
- **Chưa huấn luyện/chọn mô hình và chưa dùng tập test.** Tập test được giữ cho đánh giá cuối ở tuần 7.
