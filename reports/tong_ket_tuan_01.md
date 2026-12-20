# Tổng kết tuần 1 · Thu thập và kiểm tra dữ liệu

**Đề tài** · Phân tích và dự đoán giá thuê phòng trọ tại TP.HCM từ dữ liệu tin đăng trực tuyến.

Tuần 1 đã chốt **Kaggle và Phongtro123** làm hai nguồn chính của đồ án. Tổng cộng **10.265 dòng ứng viên** được bàn giao cho tuần 2. Số phòng dùng trong phân tích sẽ được xác định sau khi rà phạm vi và lọc tin đăng lại. [Danh mục bàn giao](danh_muc_du_lieu_tuan_01.csv)

## Dữ liệu đã chốt

| Nguồn | Số dòng | Ngày đăng đọc được | Kết quả kiểm tra |
| --- | ---: | --- | --- |
| **Vietnam House Rent Dataset v1 trên Kaggle** | 5.265 | 07/09/2015–07/08/2022 | Lọc từ 9.733 dòng TP.HCM. Có 28 nhãn khu vực gốc, 103 dòng chưa xác định ngày đăng và 60 dòng được gắn cờ để rà giá hoặc diện tích. Dùng `source_row` để tra dòng gốc. [CSV Kaggle](../data/interim/kaggle_hcm_room_candidates.csv) |
| **Phongtro123 · Đợt thu 15/12/2026** | 5.000 | 22/10/2025–15/12/2026 | Thu từ 473 trang danh sách và lọc trùng theo mã tin. Cả 5.000 dòng có giá tháng, diện tích, khu vực và ngày đăng hiển thị. Có 23 nhãn khu vực gốc và 21 dòng được gắn cờ để rà giá hoặc diện tích. [CSV Phongtro123](../data/interim/phongtro123_room_candidates.csv) |

## Kết quả và giới hạn

- **Kaggle** · Cả 50 dòng được chọn kiểm tra đều khớp với CSV gốc về giá quy đổi, diện tích và khu vực. Rà tiêu đề phát hiện 3 dòng trong mẫu ngẫu nhiên có giá khác cột giá hoặc mức khởi điểm. Mẫu gắn cờ còn có một tin thanh lý dãy trọ và một tin có thể cho thuê nguyên tầng. Các ca này được ghi lại để tuần 2 xử lý. [Bảng đối chiếu mẫu](../data/interim/kiem_tra_mau.csv) · [Báo cáo thu thập](thu_thap.md)
- **Phongtro123** · Tiêu đề và mô tả ngắn cho phép nhận diện từ khóa về nội thất, máy lạnh, gác, WC riêng và chỗ để xe. Có 748 dòng đạt ít nhất 8 trường theo cách đếm của script, hoặc 278 dòng khi bỏ dấu hiệu loại phòng suy từ tiêu đề. Ô trống ở cột tiện nghi được hiểu là chưa có thông tin. Cần rà lại từ khóa phủ định và kiểm trang chi tiết khi cần xác nhận thuộc tính. [Báo cáo Phongtro123](thu_thap_phongtro123.md)
- **So sánh hai nguồn** · Hai khoảng ngày đăng đã biết nằm ở các giai đoạn khác nhau. Khi phân tích chênh lệch giá, cần giữ thông tin nguồn và năm đăng để xem xét đồng thời ảnh hưởng của thời kỳ và cách chọn tin.

## Lưu ý về mẫu Phongtro123

**Mẫu Phongtro123 được giữ riêng làm kết quả thử kỹ thuật.** Tệp `phongtro123_pilot.csv` có **40 bản ghi từ 2 trang công khai**, đọc được giá theo tháng và diện tích. Mẫu chưa được xác minh loại phòng hay lọc tin đăng lại. Trong danh mục bàn giao, tệp có trạng thái `pilot_only` và nằm ngoài dữ liệu làm sạch, phân tích, huấn luyện và đánh giá mô hình của đồ án. [Tệp mẫu Phongtro123](../data/interim/phongtro123_pilot.csv) · [Danh mục bàn giao](danh_muc_du_lieu_tuan_01.csv)

## Bàn giao sang tuần 2

Tuần 2 đọc **hai dòng `status=selected`** trong danh mục. Chuẩn hóa giá thuê, diện tích, tên khu vực và ngày đăng về cùng quy ước. Giữ `source` và `source_id` để truy vết, rồi rà lỗi giá, loại hình và tin đăng lại trước khi chốt bộ sạch. Báo cáo số dòng giữ, loại hoặc gộp theo từng nguồn. [Danh mục bàn giao](danh_muc_du_lieu_tuan_01.csv) · [Kế hoạch tuần 2](../docs/ke-hoach/tuan-02-lam-sach-chuan-hoa.md)
