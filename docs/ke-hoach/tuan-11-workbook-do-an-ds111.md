# Tuần 11 · Lập workbook ghi lại quy trình đồ án DS111

[Kế hoạch triển khai](../ke-hoach-8-tuan.md) · [Hồ sơ phiên bản dữ liệu](../../reports/phien_ban_du_lieu.md) · [Kiểm tra tái lập](../../reports/kiem_tra_tai_lap.md)

**Mục tiêu** · Bàn giao một workbook giúp người chấm đi từ nguồn dữ liệu đến từng kết quả. Mỗi bước cần có đầu vào, việc đã làm, đầu ra, số liệu kiểm tra và đường dẫn minh chứng. Đề xuất dùng Excel `.xlsx` vì dễ mở bảng, lọc và xem công thức. Nếu lớp công bố mẫu workbook riêng, dùng mẫu đó.

**Tệp dự kiến** · `data/processed/workbook/Nhom31_Workbook_DS111.xlsx`. Đường dẫn này nằm trong thư mục dữ liệu cục bộ mà Git bỏ qua. Dùng lại phiên bản `DS111-W02-v1`, các báo cáo và notebook đã kiểm ở tuần 1–10. Tuần 11 tập trung hệ thống hóa bằng chứng và kiểm workbook.

## Đối chiếu yêu cầu trong ảnh

| Yêu cầu | Trạng thái hiện tại | Bằng chứng và phần cần bổ sung |
| --- | --- | --- |
| Có quy trình thu thập hoặc xây dựng bộ dữ liệu | **Đạt** | DS111 kết hợp bộ Kaggle có sẵn và Phongtro123 tự thu. Đợt Phongtro123 lưu 473 checkpoint, có 5.000 tin ứng viên và 4.979 tin sạch. Ghi rõ bước chọn phạm vi, lấy trường bắt buộc, lọc theo mã và lưu tệp. [Danh mục đầu vào](../../reports/danh_muc_du_lieu_tuan_01.csv) · [Nhật ký Phongtro123](../../reports/thu_thap_phongtro123.md) |
| Nêu ưu, nhược điểm khi tự thu thập | **Có bằng chứng, cần viết thành mục riêng** | Ưu điểm gồm chủ động chọn phạm vi TP.HCM, loại tin, trường cần lấy và lưu checkpoint. Hạn chế gồm lấy từ trang danh sách theo một đợt, thiếu phường và dấu hiệu tiện nghi có thể xuất hiện trong văn bản phủ định. Phongtro123 được đối chiếu bổ sung 40 tin với checkpoint lưu trữ, cả 40 khớp giá, diện tích và khu vực. [Nhật ký Phongtro123](../../reports/thu_thap_phongtro123.md) · [Kiểm nguồn tuần 10](../../reports/tong_ket_tuan_10.md#2-độ-phủ-và-kiểm-nguồn) |
| Dữ liệu có sẵn trên Kaggle có minh chứng minh bạch | **Có hồ sơ truy vết** | Có URL, tài khoản phát hành `vanviethieuanh`, bản `v1`, ngày tải, tệp ZIP, SHA-256 và cách gắn `source_row` để đối chiếu về CSV gốc. Hồ sơ tuần 1 ghi CC0 theo metadata tại thời điểm thu. Tệp `hcm.csv` lưu có 9.733 dòng, trong khi mô tả nguồn được ghi nhận là 5.000. Dùng số dòng đo từ tệp và ghi rõ khác biệt. Đưa lịch sử này vào workbook. [Trang Kaggle](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) · [Hồ sơ xác minh tuần 1](../../reports/thu_thap.md) |
| Có công việc bổ sung với dữ liệu có sẵn | **Đạt** | Đã sàng lọc tin phòng trọ, chuẩn hóa và lọc trùng, bổ sung Phongtro123, chia train/test theo nhóm, phân tích giá/m² và so sánh ba phương pháp dự đoán. Đây là các bước DS111 thực hiện trên đầu vào đã chọn. [Làm sạch và chia tập](../../reports/tong_ket_tuan_02.md) · [So sánh mô hình](../../reports/tong_ket_tuan_05.md) |
| Dữ liệu có cấu trúc dạng bảng | **Đạt** | `rentals_clean.csv` có **10.119 dòng và 33 cột**, một dòng ứng với một tin trong bảng sạch. Các cột có nhóm mô tả, kết quả chuẩn hóa, khóa và trường truy vết. [Bảng sạch](../../data/processed/rentals_clean.csv) · [Hồ sơ phiên bản](../../reports/phien_ban_du_lieu.md) |
| Hiểu cột, ý nghĩa và tần số | **Đạt về bằng chứng, cần gom vào workbook** | Đã có từ điển theo nguồn, thống kê khuyết, tần số theo nguồn/khu vực/nhóm diện tích và mô tả dấu hiệu tiện nghi. Workbook cần nêu phạm vi của từng bảng, kiểu và đơn vị của từng cột, cùng cách tính tỷ lệ. [Từ điển](../../reports/tu_dien_du_lieu.csv) · [Chất lượng EDA](../../reports/eda_chat_luong.csv) · [EDA khu vực](../../reports/eda_theo_khu_vuc.csv) · [Độ phủ từng trường](../../reports/tuan_10/do_phu_thuoc_tinh.csv) |
| Quy mô trên 200 mẫu | **Đạt** | Bộ sạch có **10.119 tin duy nhất theo `record_id`**, thuộc 9.718 nhóm. Train có 8.098 tin, test có 2.021 tin. 6.063 dòng dự đoán là kết quả của 3 phương pháp trên cùng 2.021 tin test. [Danh sách chia](../../data/processed/split.csv) · [Hồ sơ phiên bản](../../reports/phien_ban_du_lieu.md) |
| Có workbook kèm theo để ghi từng quá trình | **Còn thiếu tệp bàn giao** | Workspace có 6 notebook, báo cáo từng tuần, hình và bảng CSV. Chưa thấy tệp workbook bảng tính dành cho việc tổng hợp toàn bộ quy trình. Đầu ra tuần 11 là workbook có mục lục và kiểm tra cuối. |

Ảnh dùng ngưỡng **trên 200 mẫu**. Kết quả **234/10.119 tin** đạt mốc 8 trong 14 trường nghiệp vụ là phép kiểm với đề cương nội bộ, nên ghi riêng trong sheet chất lượng dữ liệu. Ảnh cho biết workbook được cộng điểm và thầy chấm theo xếp hạng. Đồ án nên cung cấp bằng chứng rõ cho từng mục để người chấm có thể kiểm. [Kết quả mốc 8 trường](../../reports/tuan_10/kiem_tra_8_thuoc_tinh.csv)

**Phạm vi xác minh nguồn** · Lần rà hiện tại kiểm ZIP Kaggle lưu cục bộ, xác nhận `hcm.csv` khớp byte với tệp trong ZIP, và kiểm SHA-256 của hai CSV ứng viên cùng CSV mẫu kỹ thuật theo danh mục. Trang Kaggle mở được theo đúng URL, phần metadata giấy phép trong kế hoạch dẫn theo hồ sơ đã lưu. Trường giấy phép Phongtro123 trong danh mục hiện để trống. [Trang nguồn](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) · [Danh mục nguồn](../../reports/danh_muc_du_lieu_tuan_01.csv)

## Bố cục workbook

| Sheet | Nội dung chính | Nguồn và kết quả cần có |
| --- | --- | --- |
| `00_TongQuan` | Đề tài, câu hỏi nghiên cứu, phiên bản, tổng số tin, chú giải train/CV/test, mục lục sheet | Tóm tắt 10.119 sạch, 8.098 train và 2.021 test, giá đo theo đồng/tháng. |
| `01_NhatKy` | Ghi từng giai đoạn từ thu thập đến báo cáo và Power BI | Mỗi dòng gồm mã bước, mốc tuần/ngày có hồ sơ, đầu vào, thao tác, đầu ra, số liệu kiểm, quyết định và vị trí minh chứng. |
| `02_Nguon` | Kaggle, Phongtro123 và lô thử Phongtro123 | Ghi URL, người phát hành, lô/phiên bản, kỳ đăng, ngày thu/tải, số dòng, tên tệp, SHA-256 hoặc số checkpoint, phạm vi xác minh và hạn chế. |
| `03_MauDuLieu` | Bảng minh họa cấu trúc tin | Chọn 300 tin train từ [CSV Power BI](../../data/processed/powerbi/train_eda.csv), 150 mỗi nguồn. Sắp theo `listing_key` trong Python trước khi lấy mẫu với seed 11. Xuất STT, nguồn, khu vực, diện tích, giá tháng và giá/m². Giữ khóa gốc, địa chỉ, nội dung tin và trường truy vết trong tệp nội bộ. |
| `04_TuDien` | Hiểu biến và biết dùng ở bước nào | Mô tả 33 cột của bản sạch với tên, kiểu, đơn vị, ý nghĩa, cách xử lý giá trị thiếu và vai trò. Đánh dấu `price_vnd` là mục tiêu, `area_m2` và `district` là đầu vào mô hình. |
| `05_ChatLuong_TanSo` | Số dòng theo bước, tần số nhóm và dữ liệu khuyết | Hiển thị 10.265 ứng viên → 10.125 sau chuẩn hóa → 10.119 sạch. Tạo bảng đếm/tỷ lệ theo nguồn, khu vực và nhóm diện tích. Tách số liệu toàn bộ bảng sạch với số liệu train. |
| `06_EDA` | Thống kê giá, diện tích và giá/m² | Trích bảng trung vị/tứ phân vị, một biểu đồ giá/m² theo nhóm diện tích, và ví dụ hai khu vực. Ghi đơn vị, tập train, cỡ mẫu và CSV đã tạo bảng. |
| `07_MoHinh` | Cách chia, mô hình, kiểm định chéo và đánh giá | 5 fold theo nhóm. Một bảng CV và một bảng test ba phương pháp có MAE, RMSE, R² và MAPE nếu có. Ghi cấu hình Random Forest đã chọn và một nhận xét sai số nhóm giá thấp. |
| `08_MinhChung` | Nối phát hiện với tệp, ô mã và báo cáo | Mỗi yêu cầu trong ảnh có dòng trạng thái và bằng chứng. Truy vết năm câu hỏi đồ án đến sheet, bảng CSV, notebook và vị trí báo cáo/slide khi có. |
| `09_NghiemThu` | Kiểm tra trước bàn giao | Ghi kiểm chính tả, kiểu số, tổng, công thức, nguồn trích, quyền chia sẻ, kết quả mở trên máy khác và phiên bản workbook. |

Ví dụ dòng nhật ký cho bước chuẩn hóa và lọc trùng.

| Mã bước | Đầu vào | Thao tác và quyết định | Đầu ra | Kiểm tra |
| --- | --- | --- | --- | --- |
| `D02` | 5.265 ứng viên Kaggle + 5.000 ứng viên Phongtro123 | Chuẩn hóa giá và diện tích, tách ca cần rà, gộp tin đăng lại đã xác minh, lưu danh sách chia | `rentals_clean.csv`, `split.csv` | `10.265 − 23 − 117 − 6 = 10.119`, không trùng `record_id`, giao nhóm train/test bằng 0. [Thống kê chuẩn hóa](../../reports/thong_ke_lam_sach.csv) · [Thống kê lọc trùng](../../reports/thong_ke_loc_trung.csv) |

## Lịch tuần 11

| Ngày | Đầu vào | Việc thực hiện | Đầu ra và tiêu chí đạt |
| --- | --- | --- | --- |
| **1 · Lập khung và xác minh nguồn** | Ảnh hướng dẫn, danh mục nguồn, log thu thập, tổng kết tuần 1–2 | Tạo 10 sheet, điền mục lục. Ghi ưu/nhược điểm tự thu và hồ sơ Kaggle. Tạo dòng nhật ký theo từng bước, ghi riêng lô thử 40 tin và lô 5.000 ứng viên Phongtro123. | Ba sheet 00–02 có đủ phiên bản, ngày thu/tải, kỳ đăng, cách kiểm và tệp minh chứng. |
| **2 · Hiểu cột và kiểm dữ liệu** | Bản sạch, danh sách chia, từ điển, CSV train và báo cáo độ phủ | Điền mẫu 300 tin và tính giá/m² theo từng dòng. Chốt từ điển 33 cột, ghi `group_id` dùng chia nhóm. Tạo bảng tần số theo nguồn/khu vực/nhóm diện tích và bảng khuyết. Ghi cách đếm cột tiện nghi và mốc 8 trường. | Sheet 03–05 có bảng mẫu đúng 300 dòng, các thống kê có phạm vi và mẫu số. Tổng theo nguồn khớp **5.140 + 4.979 = 10.119**. |
| **3 · Chốt EDA và mô hình** | Bảng EDA, CV, test, MAPE, sai số theo nhóm và biểu đồ | Lấy các chỉ số đã kiểm, ghi rõ EDA trên train và CV 5 fold dùng để chọn cấu hình. Ghi ba kết quả trên cùng 2.021 tin test. Thêm lý do dùng MAE và phạm vi diễn giải. | Sheet 06–07 phân biệt train/CV/test. MAE test Random Forest **681.234 đồng/tháng**, MAPE **23,92%**, khớp nguồn. [Điểm test](../../reports/ket_qua_test.csv) · [MAPE](../../reports/tuan_10/mape_test.csv) |
| **4 · Truy vết và kiểm công thức** | Các sheet đã điền, notebook, báo cáo và bảng đối chiếu | Nối 5 câu hỏi tới bằng chứng và ghi các mục trong ảnh tại sheet 08. So tổng, số mẫu, đơn vị và công thức với CSV gốc. Điền kết quả kiểm tại sheet 09. | Ít nhất một bằng chứng kiểm được cho từng yêu cầu và câu hỏi nghiên cứu. Tổng tần số khớp mẫu số tương ứng, công thức xử lý diện tích dương và giá tính đúng đơn vị. |
| **5 · Rà tính mở được và bàn giao** | Workbook, kết quả kiểm và quy định lớp nếu có | Mở lại bằng Excel từ bản sao, thử các sheet, bộ lọc, mục lục và font tiếng Việt. Kiểm các phép tính dùng dữ liệu trong workbook. Ghi phiên bản và đường dẫn tệp bàn giao. | Tệp `.xlsx` mở được, 10 sheet có nội dung, công thức hiện kết quả, các minh chứng tra được. Bản dùng để nộp giữ rõ phạm vi dữ liệu và giới hạn của đồ án. |

## Nghiệm thu tuần 11

- [ ] Workbook ghi đủ các giai đoạn **thu thập → làm sạch/lọc trùng → chia tập → EDA → mô hình/CV → test → báo cáo/Power BI**.
- [ ] Có thông tin nguồn và phép kiểm Kaggle, cùng ưu/nhược điểm của Phongtro123 tự thu.
- [ ] Có từ điển cột, kiểu và đơn vị, bảng tần số và khuyết với mẫu số rõ ràng.
- [ ] Các mốc **10.119 sạch**, **8.098 train**, **2.021 test** và mẫu workbook **300 tin train** có nhãn phạm vi đúng.
- [ ] Các bảng EDA, CV, test khớp nguồn, số làm tròn đúng và liên kết tới minh chứng hoạt động trong workspace.
- [ ] Workbook mở được trên bản sao. Sheet nghiệm thu ghi trạng thái và thông tin bàn giao.
