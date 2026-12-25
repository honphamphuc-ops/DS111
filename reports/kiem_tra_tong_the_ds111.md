# Biên bản kiểm tra tổng thể đồ án DS111

**Kết luận** · Đã chạy lại đủ 6 notebook và 3 script trên bản sao cục bộ. Cả **46 đầu ra được tạo lại** đều trùng SHA-256 với bản gốc. Đã đối chiếu chỉ số của cả ba mô hình với bộ tệp Nhóm 31. Phát hiện một liên kết cũ trỏ tới script Chợ Tốt ngoài repo và đã sửa. [Kế hoạch kiểm tra](../docs/ke-hoach/kiem-tra-doi-chieu-do-an-ds111.md)

## Kết quả theo công đoạn

| Công đoạn | Kết quả kiểm |
| --- | --- |
| Nguồn đầu vào | SHA-256 của các CSV trong danh mục khớp. Đã mở ZIP Kaggle và xác nhận `hcm.csv` trùng byte với bản giải nén. Notebook đọc được hồ sơ nguồn Kaggle và checkpoint Phongtro123 đã lưu. [Danh mục nguồn](danh_muc_nguon_du_lieu.csv) |
| Làm sạch, lọc trùng và chia tập | Tạo lại 10.119 tin sạch, 33 cột, 9.718 nhóm. Có 8.098 tin train thuộc 7.774 nhóm và 2.021 tin test thuộc 1.944 nhóm. Các khóa tin duy nhất và giao nhóm train/test bằng 0. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) |
| EDA và đặc trưng | Notebook EDA và notebook đặc trưng tái tạo các bảng EDA, biểu đồ và bảng đặc trưng. Dữ liệu EDA dùng train. Hai đầu vào mô hình là diện tích và khu vực. [EDA](nhan_xet_eda.md) · [Bàn giao đặc trưng](ban_giao_dac_trung.md) |
| Huấn luyện và giải thích | Notebook huấn luyện và notebook giải thích tạo lại các fold, kết quả kiểm định chéo, ba mô hình đã lưu và biểu đồ độ quan trọng. Quy tắc chọn theo MAE validation tiếp tục chọn Random Forest. Mỗi nhóm train thuộc một fold validation. [Bảng CV](tong_hop_cv.csv) · [Giải thích](giai_thich_mo_hinh.md) |
| Đánh giá | Notebook đánh giá tạo lại **6.063 dự đoán** của ba phương pháp trên cùng tin test. Kiểm lại giá thật, dấu phần dư và tính độc lập MAE, RMSE, R², MAPE từ các dự đoán. [Điểm test](ket_qua_test.csv) · [MAPE](tuan_10/mape_test.csv) |
| Báo cáo và slide Nhóm 31 | Tại thời điểm kiểm, Word và PDF cùng nội dung văn bản. PDF lúc đó có 10 trang, gồm 7 trang nội dung. Khi chạy đối chiếu, bộ PPTX và PDF có 13 slide, chữ và chỉ số trên từng slide khớp. Lần đối chiếu đã kiểm đủ **34 mã SHA-256** của bộ tệp lúc đó. Danh mục hiện tại có **33 tệp**, gồm bộ trình bày 17 slide theo đề cương và 4 slide dự phòng. [Báo cáo Word hiện tại](tuan_10/Nhom31_Bao_cao_PowerBI.docx) · [Slide cập nhật](tuan_10/Nhom31_Slides.pdf) |
| Power BI | Tạo lại hai CSV trùng với gói demo và dựng được PBIP. Script demo độc lập cho đúng **148 tin train** ở Kaggle – Quận 1 và **407 tin test** nhóm dưới 2,5 triệu của Random Forest. PBIX mở được dưới dạng tệp kiểm tra cấu trúc, có mô hình dữ liệu nhúng và ba trang. Phép kiểm lần này dùng Python và tệp dự án. [Gói demo đã đối chiếu](tuan_10/demo/README.md) |

| Mô hình | MAE test (đồng/tháng) | RMSE test (đồng/tháng) | R² test | MAPE test |
| --- | ---: | ---: | ---: | ---: |
| Trung vị khu vực | 917.625 | 1.195.031 | 0,215 | 32,39% |
| Ridge | 724.261 | 980.394 | 0,472 | 25,20% |
| Random Forest | **681.234** | **928.908** | **0,526** | **23,92%** |

Mốc **681.213 đồng/tháng** là MAE kiểm định chéo dùng để chọn cấu hình. Mốc **681.234 đồng/tháng** là MAE test giữ riêng dùng khi báo cáo kết quả cuối. [Kiểm định chéo](tong_hop_cv.csv) · [Kết quả test](ket_qua_test.csv)

## Lỗi đã sửa và phần còn mở

| Hạng mục | Kết quả |
| --- | --- |
| Liên kết script Chợ Tốt | Kế hoạch tuần 1 có liên kết đến `scripts/crawl_chotot.py`, tệp ngoài repo. Đã sửa cách dẫn và thêm liên kết tới tổng kết nguồn thực tế. Khi rà lại Markdown hiện có trong Git, số liên kết thiếu tệp tại workspace bằng **0**. [Kế hoạch tuần 1](../docs/ke-hoach/thu-thap-du-lieu.md) |
| Liên kết trên GitHub | README trỏ tới các tệp có trong Git. Một số báo cáo quy trình trỏ tới dữ liệu, mô hình hoặc hồ sơ nộp bài lưu cục bộ theo `.gitignore`. Các đường dẫn này dùng khi tái lập trên workspace. |
| Workbook theo hướng dẫn trong ảnh | Tại thời điểm chạy đối chiếu, các notebook, bảng tần số, từ điển và log đã đủ làm đầu vào. Workbook Excel sau đó được hoàn thành và nghiệm thu ở tuần 11. [Tổng kết tuần 11](tong_ket_workbook.md) |
| Độ phủ thuộc tính | **234/10.119 tin (2,31%)** đạt ít nhất 8 trong 14 trường nghiệp vụ được kiểm. Quy mô trên 200 mẫu trong ảnh đã đạt. Hai yêu cầu cần ghi riêng khi trình bày. [Độ phủ](tuan_10/kiem_tra_8_thuoc_tinh.csv) |
| Thông tin nộp học phần | Ô Ngành trên Word còn trống theo bàn giao Nhóm 31. Giờ, kênh và các mục nộp phụ thuộc thông báo lớp. [Bàn giao tuần 10](tong_ket_ban_giao_do_an.md) |

## Nhật ký lần chạy

- Đã chạy **48 ô mã** trong các sáu notebook theo quy trình, sau đó chạy script MAPE/độ phủ, script xuất CSV Power BI và script dựng PBIP. Tổng thời gian chạy các bước khoảng **114 giây** trên máy hiện tại.
- Các đầu ra khớp gồm **35 CSV**, **7 PNG**, **2 JSON** và **2 Joblib**. Phép so SHA-256 sau khi chạy xác nhận các tệp gốc đã kiểm còn nguyên giá trị.
- Bản sao, log và kết quả từng phép kiểm nằm tại `.venv/doisoat-ds111-yz49goil/`. `run.json` lưu trạng thái các lần chạy và đối chiếu đầu ra. `delivery.json` lưu kiểm tra mô hình, tài liệu và gói demo.

## Chạy đối chiếu lần 2

- Đã chạy lại **6 notebook và 3 script** trên bản sao mới. Cả **46 đầu ra** khớp SHA-256 với bản gốc. Các chỉ số test của ba mô hình khớp lần đối chiếu trước. Tổng thời gian chạy các bước khoảng **91 giây**.
- Đối chiếu bổ sung **40/40 tin Phongtro123** với 37 checkpoint đã lưu. Các trường giá, diện tích và khu vực đều khớp.
- Đã dùng hai CSV Power BI vừa tạo để chạy script demo trên bản sao. Kết quả khớp **148 tin Kaggle – Quận 1** và **407 tin test** thuộc nhóm dưới 2,5 triệu đồng/tháng. Dự án PBIP tạo lại đủ ba trang.
- Bộ tệp Nhóm 31 có **34/34 tệp** đúng SHA-256. Word/PDF và PowerPoint/PDF khớp số liệu. Tại thời điểm kiểm, hai mục còn mở là Workbook Excel và thông tin Ngành.
- Nhật ký lần chạy này nằm ở `.venv/doisoat-ds111-lmj5zfmd/`. Các tệp chính gồm `run.json`, `delivery.json`, `source-sample.json` và `verify-rebuilt-powerbi/check.log`.
