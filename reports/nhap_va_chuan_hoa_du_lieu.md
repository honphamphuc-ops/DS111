# Tuần 2 · Nhập và chuẩn hóa dữ liệu ngày 1–2

Đã nhập hai tệp `selected` của tuần 1, kiểm số dòng và SHA-256, rồi đối chiếu từng tin với dòng CSV Kaggle hoặc checkpoint Phongtro123. [Danh mục bàn giao](danh_muc_nguon_du_lieu.csv) · [Notebook đã chạy](../notebooks/lam_sach_va_chia_tap.ipynb)

## Số dòng bàn giao

| Nguồn | Đầu vào | Loại có căn cứ | Chờ rà | Chuẩn hóa ngày 2 |
| --- | ---: | ---: | ---: | ---: |
| Kaggle | 5.265 | 23 | 96 | 5.146 |
| Phongtro123 | 5.000 | 0 | 21 | 4.979 |
| **Tổng** | **10.265** | **23** | **117** | **10.125** |

Các tin bị loại có tiêu đề cho thấy rõ là bán hoặc thanh lý dãy trọ, ký túc xá hoặc chỗ ngủ, thuê theo giờ hay nhường chỗ ở ghép. Trong 117 dòng chờ rà, có 65 dòng ngoài khoảng diện tích tham chiếu, 10 dòng ngoài khoảng giá, 4 dòng có giá trong tiêu đề khác giá lưu, và 38 dòng có loại phòng chưa rõ. Số đếm dùng lý do chính cho mỗi dòng. Bảng rà giữ cả các cờ bổ sung và đường dẫn về dữ liệu gốc. [Thống kê làm sạch](thong_ke_lam_sach.csv) · [Bảng rà soát](../data/interim/tin_can_ra_soat.csv)

## Quy ước chuẩn hóa

- **Giá và diện tích** · Giữ giá trị nguồn và cột dùng chung theo VND/tháng và m². Phongtro123 ghi giá theo tháng trên trang. Với Kaggle, kỳ tính tháng là giả định của bộ tin thuê và được ghi tại `price_period_status`. Giá ngoài 500.000–15.000.000 VND hoặc diện tích ngoài 8–80 m² đi vào bảng chờ rà.
- **Khu vực** · Chuẩn hóa các biến thể chữ hoa, dấu và lỗi ghi tên đã nhận diện. Giữ `district_raw` để truy vết. Nhãn Thủ Đức của Phongtro123 và Quận Thủ Đức lịch sử của Kaggle được giữ riêng vì chưa rõ chúng có cùng phạm vi. Phường chỉ được điền khi tách được từ địa chỉ Kaggle.
- **Ngày đăng và tiện nghi** · Chuẩn hóa ngày đăng theo ngày địa phương, giữ thời gian thu riêng. Có 101 dòng Kaggle trong bộ trung gian chưa xác định được ngày đăng và vẫn đủ các trường bắt buộc. Ô trống ở cột tiện nghi thể hiện chưa có thông tin. Giá trị `mentioned` chỉ ghi nhận từ khóa của nguồn.

Ngày 3 nhận [CSV chuẩn hóa 10.125 dòng](../data/interim/rentals_standardized.csv), [bảng rà soát](../data/interim/tin_can_ra_soat.csv) và [từ điển dữ liệu](tu_dien_du_lieu.csv). Các khóa theo nguồn và đường dẫn đối chiếu sẵn sàng cho bước kiểm tra tin đăng lại.
