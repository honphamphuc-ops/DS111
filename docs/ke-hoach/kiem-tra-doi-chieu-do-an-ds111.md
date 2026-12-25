# Kế hoạch kiểm tra và đối chiếu đồ án DS111

**Mục tiêu** · Chạy lại quy trình từ dữ liệu đã lưu, kiểm các điểm dễ sai và đối chiếu toàn bộ số liệu dùng trong báo cáo, slide và demo. Bản làm việc đặt dưới `.venv/`, cùng môi trường Python đã dùng cho `DS111-W02-v1`.

| Bước | Đầu vào và cách thực hiện | Kết quả cần kiểm |
| --- | --- | --- |
| 1 · Nguồn và phiên bản | So danh mục tuần 1, tệp ứng viên, mẫu rà và checkpoint đã lưu. Kiểm mã SHA-256, phân biệt mẫu thử với đợt được chọn. | Hai nguồn được chọn có 5.265 và 5.000 ứng viên. |
| 2 · Làm sạch và chia tập | Chạy notebook làm sạch trong bản sao với các nhãn lọc trùng đã rà. Đếm tin, kiểm khóa và giao nhóm. | 10.119 tin sạch, 8.098 train, 2.021 test. Giao nhóm bằng 0. |
| 3 · EDA, đặc trưng và mô hình | Chạy các notebook EDA, đặc trưng, huấn luyện và giải thích theo thứ tự. Rà cỡ mẫu EDA, đặc trưng, các fold và cấu hình mô hình. | EDA dùng train, chọn Random Forest theo MAE validation, các kết quả khớp bản gốc. |
| 4 · Đánh giá và demo | Chạy notebook đánh giá, script tính MAPE/độ phủ, xuất CSV Power BI và kiểm demo bằng Python. | 6.063 dự đoán trên 2.021 tin, chỉ số test và các lát cắt demo khớp bảng gốc. |
| 5 · Đối chiếu bàn giao | So số bên trong Word/PDF và slide/PDF, kiểm danh mục SHA-256, cấu trúc PBIX/PBIP và tình trạng workbook. | Danh sách hạng mục đạt, sai lệch, cách xử lý và những phần cần xác nhận. |

Ghi riêng các mức **khớp byte**, **khớp số liệu** và **còn giới hạn kiểm tra**. Mỗi lỗi cần có biểu hiện, phạm vi ảnh hưởng và kết quả kiểm lại sau khi sửa. Dữ liệu nguồn kiểm theo bản lưu, thời gian thu thập và phạm vi mẫu trong hồ sơ.

[Hồ sơ dữ liệu](../../reports/phien_ban_du_lieu.md) · [Biên bản tái lập trước đó](../../reports/kiem_tra_tai_lap.md) · [Kế hoạch Workbook](workbook-do-an-ds111.md)

[Biên bản và kết quả chạy lại](../../reports/kiem_tra_tong_the_ds111.md)
