# Tuần 9 · Báo cáo tổng kết DS111 trong Power BI

Báo cáo dùng bộ dữ liệu `DS111-W02-v1` đã chốt từ Kaggle và Phongtro123. Giá trong báo cáo là **giá thuê rao**, tính theo đồng/tháng. Dữ liệu Kaggle có tin đăng trong giai đoạn 2015–2022, còn Phongtro123 có tin đăng trong giai đoạn 2025–2026. Khi đọc chênh lệch giá giữa hai nguồn, cần đặt kết quả trong bối cảnh hai giai đoạn thu thập. [Hồ sơ phiên bản dữ liệu](phien_ban_du_lieu.md)

## Mở và làm mới báo cáo

1. Mở `DS111_TongKet.pbix` trong Power BI Desktop để xem báo cáo cùng dữ liệu đã nạp. Khi sao chép dự án nguồn, giữ tệp `.pbip` cùng hai thư mục `DS111_TongKet.Report` và `DS111_TongKet.SemanticModel`. [Báo cáo Power BI](DS111_TongKet.pbix) · [Dự án nguồn](DS111_TongKet.pbip) · [Microsoft Learn · Power BI projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
2. Nếu đổi thư mục chứa CSV, vào **Home → Transform data → Edit parameters** và đặt `pDataFolder` thành đường dẫn tuyệt đối tới thư mục chứa cả hai CSV. Đường dẫn hiện dùng là `D:\DS111\data\processed\powerbi`. Trong Power Query Editor cũng có thể sửa bằng **Manage parameters**. [Microsoft Learn · Power Query parameters](https://learn.microsoft.com/en-us/power-query/power-query-query-parameters)
3. Chọn **Apply changes** nếu Power BI yêu cầu, sau đó chọn **Home → Refresh**. Kiểm số tin ở trang **Giá theo khu vực** và **So sánh mô hình** lần lượt là 8.098 và 2.021 khi đã xóa bộ lọc. Hai CSV cần có mặt tại đường dẫn tham số khi làm mới.

## Tạo lại dữ liệu

Chạy từ thư mục gốc DS111 sau khi cài các phụ thuộc Python theo README.

```powershell
.\.venv\Scripts\python.exe .\scripts\export_powerbi.py
```

Script nối dữ liệu sạch với khóa chia tập và kết quả dự đoán, kiểm phiên bản dữ liệu, khóa và phần dư trước khi xuất. Hai CSV chỉ giữ các trường dùng trong báo cáo và khóa thay thế. Power Query đọc UTF-8 và dùng thiết lập vùng `en-US` cho số có dấu chấm thập phân. [Script xuất CSV](../scripts/export_powerbi.py) · [Microsoft Learn · Text/CSV](https://learn.microsoft.com/en-us/power-query/connectors/text-csv)

| Tệp | Số dòng | Nội dung |
| --- | ---: | --- |
| [`train_eda.csv`](../data/processed/powerbi/train_eda.csv) | 8.098 | Một dòng mỗi tin train, dùng cho thống kê về giá và diện tích. |
| [`test_predictions.csv`](../data/processed/powerbi/test_predictions.csv) | 6.063 | Ba dự đoán mỗi tin cho 2.021 tin test thuộc 1.944 nhóm. Dùng cho mọi kết quả đánh giá. |

Bảng nguồn và khu vực lọc cả train lẫn test. Bảng mô hình và nhóm giá lọc riêng test. Khi thêm thư mục thử, có thể dùng `--output-dir` cho script xuất CSV và `--data-folder` để đặt tham số nguồn khi dựng dự án Power BI mới. [Script dựng dự án](../scripts/build_powerbi_project.py)

## Đọc ba trang

| Trang | Bảng và biểu đồ | Bộ lọc |
| --- | --- | --- |
| **Giá theo khu vực** | Số tin train, diện tích trung vị, giá tháng trung vị và trung vị giá/m² theo khu vực và nguồn. Giá/m² được tính cho từng tin trước khi lấy trung vị. | Nguồn, khu vực |
| **So sánh mô hình** | Điểm test của Trung vị khu vực, Ridge và Random Forest. Bảng hiển thị số tin, số nhóm, MAE, RMSE, R², phần dư trung bình và tỷ lệ giảm MAE so với Trung vị khu vực. | Nguồn, khu vực |
| **Sai số theo nhóm** | Bảng sai số theo nhóm giá, nguồn và khu vực. Random Forest là lựa chọn mặc định. Các nhóm dưới 30 tin có cờ cỡ mẫu nhỏ. | Nguồn, khu vực, mô hình, nhóm giá |

Phần dư bằng giá rao thực trừ giá dự đoán. Phần dư dương cho biết mô hình dự đoán thấp hơn giá rao. Nhóm giá được gán từ giá rao thực theo các mốc 2,5, 3,5 và 4,5 triệu đồng/tháng, với giá đúng mốc thuộc nhóm phía trên. MAE, RMSE và R² hiển thị khi phạm vi tính ứng với một mô hình. Số tin và số nhóm luôn đếm theo khóa duy nhất.

## Kết quả đối chiếu

Đã truy vấn DAX trên mô hình đang chạy trong Power BI Desktop sau khi làm mới. Các giá trị khớp với Python sau khi làm tròn theo đơn vị hiển thị. [EDA](eda_tong_quan.csv) · [Điểm test](ket_qua_test.csv) · [Sai số theo nhóm](sai_so_theo_nhom.csv)

| Ca kiểm tra | DAX và Python |
| --- | --- |
| Số tin train theo nguồn | Kaggle **4.120**, Phongtro123 **3.978**. |
| Giá rao trung vị train theo nguồn | Kaggle **3.000.000**, Phongtro123 **3.900.000 đồng/tháng**. |
| Số tin, số nhóm test | **2.021 tin**, **1.944 nhóm** cho mỗi mô hình. Tổng cả ba mô hình vẫn có **2.021 tin**, **1.944 nhóm** và **6.063 dự đoán**. |
| MAE toàn tập test | Trung vị khu vực **917.625**, Ridge **724.261**, Random Forest **681.234 đồng/tháng**. |
| Random Forest trên test Kaggle | **1.020 tin**, MAE **747.289 đồng/tháng**. |
| Random Forest ở nhóm giá test dưới 2,5 triệu | **407 tin**, MAE **860.047 đồng/tháng**. |

Random Forest là mô hình được chọn qua kiểm định chéo. Trên tập test, mô hình đạt RMSE **928.908 đồng/tháng**, R² **0,526**, và MAE thấp hơn mốc Trung vị khu vực **25,8%**. Xuất lại hai CSV vào thư mục khác cho mã SHA-256 trùng với hai CSV bàn giao. [Đánh giá tuần 7](tong_ket_danh_gia_mo_hinh.md)

Đã mở lại tệp `.pbix` bàn giao và làm mới từ đường dẫn gốc. Mình cũng chạy **Refresh** trên một bản sao dự án nguồn với `pDataFolder` trỏ vào thư mục CSV thứ hai. Cả hai lần kiểm đều cho 8.098 tin train, 2.021 tin test, 1.944 nhóm test, 6.063 dự đoán và MAE Random Forest 681.234 đồng/tháng.
