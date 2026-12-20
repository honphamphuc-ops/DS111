# Thu thập dữ liệu Phongtro123

Đợt này khảo sát tin phòng trọ tại TP.HCM nhằm bổ sung nguồn có ngày đăng và thông tin tiện nghi cho đồ án DS111. Mục tiêu là thu 5.000 mã tin ứng viên. Bộ dữ liệu của đợt này và mẫu thử 40 dòng có tệp riêng. [Danh sách nguồn](https://phongtro123.com/tinh-thanh/ho-chi-minh) · [Mẫu thử 40 dòng](../data/interim/phongtro123_pilot.csv)

## Kết quả

Đã xuất **5.000 mã tin ứng viên duy nhất** sau khi đọc **473 trang**, từ 21:36 đến 21:52 ngày 15/12/2026 (UTC+07:00). Có 9.460 thẻ tin qua 473 trang, tương ứng 9.251 mã tin quan sát được trước khi lọc phạm vi và trường bắt buộc. Sau sàng lọc và gộp trùng mã có 5.009 ứng viên. CSV lấy 5.000 dòng đầu theo thứ tự lấy trang.

| Kiểm tra | Kết quả |
| --- | ---: |
| Giá tháng, diện tích dương và có khu vực | 5.000 |
| Có ngày đăng hiển thị của nguồn | 5.000 |
| Nhãn khu vực gốc | 23 |
| Gắn cờ giá hoặc diện tích ngoài khoảng rà soát | 21 |
| Ít nhất 8 trường theo cách đếm của script | 748 |
| Ít nhất 8 trường khi loại dấu hiệu loại phòng suy từ tiêu đề khỏi cách đếm | 278 |

Ngày đăng hiển thị nằm từ 22/10/2025 đến 15/12/2026. Có 2.052 dòng nhắc nội thất, 1.208 nhắc gác, 827 nhắc máy lạnh hoặc điều hòa, 306 nhắc WC riêng và 222 nhắc chỗ để xe. Các số này đếm dấu hiệu trong văn bản, cần rà phủ định và nhầm loại tin trước khi dùng làm đặc trưng mô hình.

CSV đã được đối soát từng dòng với các tệp theo trang và có SHA-256 `11cd80c7774ee526138b2a9f2585d670b38ac85b8d6b390f3ef4e0b657f5d8ff`. Mục tiêu số lượng đạt ở bước thu ứng viên. Để chốt số phòng đủ dùng, bước làm sạch cần rà tin đăng lại khác mã, loại phòng và mức độ đầy đủ của các trường ở trang chi tiết.

## Phương pháp thu thập

- Đọc tuần tự HTML của các trang danh sách công khai. Script kiểm tra `robots.txt` trước khi tải trang, nghỉ giữa các yêu cầu và dừng khi gặp giới hạn, lỗi truy cập hoặc trang lặp. [robots.txt](https://phongtro123.com/robots.txt)
- Lấy mã tin, giá có đơn vị theo tháng, diện tích, khu vực và thời điểm đăng khi có. Sàng lọc loại tin theo tiêu đề và giữ một dòng mỗi mã tin. Giá và diện tích ngoài khoảng tham chiếu được đánh dấu để rà.
- Trích các dấu hiệu tiện nghi từ tiêu đề và đoạn giới thiệu. Giá trị `mentioned` thể hiện có từ khóa liên quan và ô trống thể hiện chưa có thông tin. Một từ khóa có thể nằm trong câu phủ định hoặc nói về tiện ích chung, nên cần đối chiếu trước khi biến thành nhãn có/không.
- `data_field_count` đếm giá, diện tích, khu vực, dấu hiệu loại phòng, ngày đăng đọc được và từng nhóm tiện nghi được nhắc. Số này đo thông tin quan sát được ở trang danh sách. Nó chưa xác nhận từng thuộc tính của phòng theo trang chi tiết.

## Tệp và cách tái lập

- [CSV ứng viên](../data/interim/phongtro123_room_candidates.csv) lưu dữ liệu có cấu trúc. Các bản ghi theo trang trong `data/raw/phongtro123/list_checkpoints/` giúp tiếp tục từ trang đã hoàn tất.
- [Script thu thập](../scripts/crawl_phongtro123.py) chạy từ thư mục gốc. Thư viện nằm trong `requirements.txt`.

```powershell
.\.venv\Scripts\python.exe scripts/crawl_phongtro123.py --target 5000 --max-pages 600 --delay 1.0
```
