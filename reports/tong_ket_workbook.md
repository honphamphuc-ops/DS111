# Tổng kết tuần 11 · Workbook đồ án DS111

Workbook v1.1 của Nhóm 31 ghi lại quy trình phân tích và dự đoán giá thuê phòng trọ TP.HCM. Tệp có 10 sheet và dùng kết quả đã chốt của phiên bản dữ liệu `DS111-W02-v1`. Mở `00_TongQuan` để xem mục lục, `08_MinhChung` để đối chiếu yêu cầu trong ảnh và năm câu hỏi nghiên cứu, `09_NghiemThu` để xem kết quả kiểm. [Workbook Nhóm 31](../data/processed/workbook/Nhom31_Workbook_DS111.xlsx) · [Kế hoạch tuần 11](../docs/ke-hoach/workbook-do-an-ds111.md)

## Công việc đã hoàn thành

| Ngày | Đầu ra |
| --- | --- |
| 1 | Lập mục lục và nhật ký từ thu thập đến bàn giao. Ghi hồ sơ Kaggle, 473 checkpoint Phongtro123 và ưu, nhược điểm của việc tự thu thập. Giữ lô thử Phongtro123 gồm 40 tin riêng để kiểm kỹ thuật. |
| 2 | Lập bảng mẫu 300 tin train, lấy 150 tin mỗi nguồn sau khi sắp theo `listing_key` và dùng seed 11. Bảng có giá tháng và giá/m², giữ khóa nguồn, địa chỉ và nội dung tin trong tệp dự án. Hoàn thành từ điển 33 cột và bảng tần số, giá trị thiếu, độ phủ. |
| 3 | Tổng hợp kết quả EDA trên 8.098 tin train, một biểu đồ giá/m² theo nhóm diện tích, kết quả CV 5 fold theo nhóm và bảng so sánh ba phương pháp trên 2.021 tin test. |
| 4 | Nối năm câu hỏi nghiên cứu đến kết quả, CSV, báo cáo và slide. Đối chiếu số tin theo từng nguồn, mẫu số theo từng tập, công thức giá/m² và số liệu mô hình. |
| 5 | Mở bản sao và tệp bàn giao bằng Microsoft Excel. Kiểm 10 sheet, 33 mục từ điển, bộ lọc mẫu Kaggle cho ra 150 dòng, liên kết đi và về mục lục, biểu đồ EDA và 8 phép kiểm trả về **Đạt**. |

## Kết quả đối chiếu

- Dữ liệu có cấu trúc **10.119 tin sạch và 33 cột**, gồm 5.140 tin Kaggle và 4.979 tin Phongtro123. Quy mô này đáp ứng ngưỡng **trên 200 mẫu** trong ảnh. Con số **234/10.119 tin** là kết quả kiểm độ phủ theo mốc 8 trong 14 trường nghiệp vụ. [Phiên bản dữ liệu](phien_ban_du_lieu.md) · [Độ phủ 8/14 trường](tuan_10/kiem_tra_8_thuoc_tinh.csv)
- Random Forest đạt **MAE 681.234 đồng/tháng** và **MAPE 23,92%** trên toàn bộ 2.021 tin test. Bảng 300 tin trong Workbook phục vụ minh họa cấu trúc dữ liệu. [Điểm test](ket_qua_test.csv) · [Bảng MAPE](tuan_10/mape_test.csv)
- Bản v1.1 đã kiểm **300 công thức giá/m²**, **44 liên kết tệp cục bộ** và **37 liên kết nội bộ**. Các liên kết minh chứng dùng đường dẫn tương đối theo cấu trúc thư mục dự án. Workbook nằm trong `data/`, thư mục Git đang bỏ qua.

Bản v1.1 đã mở lại bằng Excel trên máy hiện tại. Sheet `09_NghiemThu` ghi trạng thái chờ kiểm trên thiết bị khác. Giấy phép Kaggle được ghi theo hồ sơ nguồn lưu ở tuần 1. Danh mục nguồn chưa có thông tin giấy phép Phongtro123. [Danh mục nguồn](danh_muc_nguon_du_lieu.csv)

## Rà soát bản v1.1

- Nhật ký dùng tên giai đoạn, ghi báo cáo Word hiện tại, bộ 21 slide và danh mục 33 tệp. [Báo cáo Word có hình Power BI](tuan_10/Nhom31_Bao_cao_PowerBI.docx) · [Slide hiện tại](tuan_10/Nhom31_Slides.pdf) · [Danh mục bàn giao](tuan_10/danh_sach_tep.csv)
- Sheet 08 dẫn đến 6 notebook theo giai đoạn, tệp demo và mục tương ứng của năm câu hỏi trong Word và slide. Sheet 07 có thêm bảng độ quan trọng hoán vị trên validation và hai ca test ẩn danh T2/C2. [Tệp demo](tuan_10/demo/Nhom31_Demo.pbix) · [Hướng dẫn đọc Power BI](huong_dan_powerbi.md)
- Đã tính lại MAE, RMSE, R² và MAPE từ 6.063 dự đoán trên 2.021 tin test. Kết quả và 8 phép nghiệm thu khớp bộ số liệu đã chốt. [Điểm test](ket_qua_test.csv) · [Bảng MAPE](tuan_10/mape_test.csv)
