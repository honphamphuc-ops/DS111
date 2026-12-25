# Kế hoạch chỉnh sửa báo cáo DS111 · Nhóm 31

Bản chỉnh sửa dựa trên báo cáo tuần 10, mẫu DS111 và kết quả đã chốt của `DS111-W02-v1`. Mục tiêu là trình bày đủ các quyết định và kết quả từ tuần 1–11, đặc biệt ở chương 3–5. [Báo cáo Word hiện tại có hình Power BI](../../reports/tuan_10/Nhom31_Bao_cao_PowerBI.docx) · [Tổng kết Workbook](../../reports/tong_ket_workbook.md)

## Bố cục và thứ tự chỉnh sửa

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra và cách kiểm |
| --- | --- | --- | --- |
| 1 · Trang đầu | Bìa tuần 10, mẫu DS111 và yêu cầu bổ sung | Giữ bìa ở trang vật lý 1, đặt trang nhận xét ở trang 2, để trống nội dung nhận xét, ngày và chữ ký. Đặt mục lục Word sau trang nhận xét. Dùng Heading 1–2, bắt đầu đánh số phần nội dung từ mục 1. | Mục lục cập nhật được, tiêu đề và số trang khớp bản PDF kiểm. Bìa và các trang đầu nằm ngoài giới hạn 5–10 trang nội dung chính của mẫu. |
| 2 · Mở đầu và bộ dữ liệu | Đề án, danh mục nguồn, kết quả mô hình, mẫu DS111 | Giữ tên **1. Giới thiệu** theo mẫu. Đoạn 1 gồm mục tiêu phân tích, phương pháp và kết quả tiêu biểu. Đoạn 2 ghi hai nguồn, phần tự thực hiện, phạm vi sử dụng AI và giá rao. Rà chương 2 để lập liên kết sang bước xử lý ở chương 3. | Hai đoạn văn, khoảng nửa trang. Các nguồn Kaggle và Phongtro123 có trích dẫn. Phân biệt lô thử 40 tin và lượt đối chiếu 40 tin. |
| 3 · Phương pháp phân tích | Các notebook từ làm sạch đến giải thích mô hình, sơ đồ quy trình, bảng lọc trùng, hồ sơ phiên bản và đặc trưng | Viết theo đầu vào, cách xử lý, đầu ra từng bước. Mô tả chuẩn hóa, rà tin ngoài phạm vi, lập nhóm, đặc trưng, pipeline, đối chứng, Ridge, Random Forest, thiết kế train/CV/test và cách tính chỉ số. | Sơ đồ đúng quy trình đã chạy. Có phép đối chiếu `10.265 − 23 − 117 − 6 = 10.119`, số nhóm giao train/test bằng 0 và tiền xử lý được fit trong từng fold. |
| 4 · Phân tích thăm dò | Notebook EDA, CSV EDA và hình đã xuất | Trình bày phân bố theo nguồn, giá tháng và giá/m² theo khu vực, quan hệ giữa giá và diện tích, giá/m² qua bốn nhóm diện tích và độ phủ tiện nghi. Ghi thời kỳ đăng, ý nghĩa giá trị trống và ngưỡng 30 tin khi đọc khu vực. | Mỗi phát hiện có chỉ số, cỡ mẫu và phạm vi **8.098 tin train**. Hình giá/m² dùng giá/m² của từng tin trước khi lấy trung vị. |
| 5 · Kết quả phân tích | Các notebook huấn luyện, giải thích và đánh giá, bảng CV/test, MAPE, hoán vị, sai số theo nhóm, hai hình đánh giá | So 11 cấu hình trên 5 fold. Trình bày điểm test của ba phương pháp, độ quan trọng bằng hoán vị, ví dụ dự đoán thay đổi, sai số theo nguồn/khu vực/dải giá và ca ẩn danh đã rà. | Tách MAE CV **681.213** khỏi MAE test **681.234 đồng/tháng** và MAPE test **23,92%**. Phân tích bao phủ năm câu hỏi của đề án qua chương 4–6. |
| 6 · Thảo luận và kết luận | Chương 6–7 cũ, bảng kết quả và giới hạn dữ liệu | Gộp thành chương **6. Thảo luận và kết luận**. Mục 6.1 trả lời năm câu hỏi, 6.2 nêu giới hạn và cách sử dụng kết quả, 6.3 ghi hướng bổ sung dữ liệu và đánh giá theo thời gian. | Có một chương cuối, rõ đơn vị giá rao và bối cảnh hai nguồn khác kỳ. Phân biệt phát hiện đã kiểm với hạng mục đề xuất. |
| 7 · Tài liệu tham khảo và duyệt bản Word | Mẫu DS111, sách/bài gốc và tài liệu thư viện, bảng CSV/notebook của nhóm | Chuẩn hóa số trích dẫn theo thứ tự xuất hiện. Dẫn nguồn dữ liệu ở chương 1–2, học liệu và cơ sở phương pháp ở chương 3–5. Ghi CSV, hình và notebook ở chú thích hoặc phụ lục minh chứng. | Mỗi số trích dẫn có mục tương ứng. Báo cáo mẫu IE313 phục vụ đối chiếu cách trình bày. So số trang, bảng, hình, mục lục và chú thích trước khi xuất bản cuối. |

## Mức chi tiết cho chương 3–5

| Mục | Nội dung và bằng chứng cần đưa vào |
| --- | --- |
| 3.1–3.2 · Quy trình, chuẩn hóa và chia tập | Truy vết từng nguồn, lọc 23 tin, giữ ngoài bộ sạch 117 tin để rà, gộp 6 dòng tin đăng lại, rồi chia theo `group_id` với seed 42. Nêu 7.774 nhóm train và 1.944 nhóm test. [Làm sạch và chia tập](../../reports/tong_ket_lam_sach_du_lieu.md) |
| 3.3 · Đặc trưng và mô hình | Giải thích vai trò của diện tích, khu vực, giá mục tiêu và khóa. Nêu chuẩn hóa diện tích, one-hot khu vực, xử lý khu vực chưa gặp, lý do dùng trung vị khu vực làm mốc, Ridge và Random Forest. [Bàn giao đặc trưng](../../reports/ban_giao_dac_trung.md) |
| 3.4 · Thiết kế thực nghiệm | Cùng fold và cùng test cho các phương pháp. MAE dùng chọn cấu hình, RMSE nhấn mạnh sai số lớn, R² đo so với trung bình và MAPE đọc cùng giá rao. Định nghĩa phần dư là giá rao trừ dự đoán. [Quy tắc chọn mô hình](../../reports/lua_chon_mo_hinh.md) |
| 4.1–4.3 · Phân bố, khu vực và diện tích | Cho cỡ mẫu, trung vị và khoảng P25–P75 theo nguồn. So Phú Nhuận với Quận 1 theo cả hai đơn vị. Nêu Spearman +0,529/+0,615, khoảng đầu–cuối của giá/m² và lưu ý diện tích nằm ở mẫu số. [Bảng và phát hiện EDA](../../reports/nhan_xet_eda.md) |
| 4.4 · Tiện nghi và chất lượng | Nêu số tin nhắc nội thất, gác lửng, máy lạnh, WC riêng trên train Phongtro123, với mẫu số 3.978. Phân biệt tỷ lệ xuất hiện từ khóa với việc phòng thực sự có tiện nghi. [Thống kê tiện nghi](../../reports/eda_tien_nghi.csv) |
| 5.1–5.2 · CV và test | Giữ bảng kết quả ba phương pháp, cấu hình đã chọn và độ lệch giữa fold. Đưa MAE, RMSE, R², MAPE vào bảng test với 2.021 tin. [Điểm CV](../../reports/tong_hop_cv.csv) · [Điểm test](../../reports/ket_qua_test.csv) |
| 5.3 · Giải thích | Hoán vị riêng từng cột 10 lần mỗi fold validation. Báo mức tăng MAE 427.715 và 301.075 đồng/tháng. Dùng ví dụ ẩn danh đã chạy để minh họa phản ứng của mô hình. [Kết quả giải thích](../../reports/giai_thich_mo_hinh.md) |
| 5.4–5.5 · Lát cắt sai số và ca rà nguồn | Đọc cùng MAE, MAPE, phần dư và cỡ mẫu. Báo sai số theo nguồn và nhóm giá, đánh dấu khu vực dưới 30 tin, làm rõ dấu phần dư ở hai ca T2/C2. [Báo cáo đánh giá](../../reports/tong_ket_danh_gia_mo_hinh.md) · [Sai số theo nhóm](../../reports/sai_so_theo_nhom.csv) |

## Tài liệu tham khảo sử dụng

- Nguồn dữ liệu ghi tên nguồn, tệp hoặc phạm vi và ngày tải/thu đã lưu. [Kaggle Vietnam House Rent Dataset](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) · [Phongtro123 TP.HCM](https://phongtro123.com/tinh-thanh/ho-chi-minh)
- Giáo trình thống kê học máy, bài gốc về Ridge và Random Forest dùng cho cơ sở phương pháp. [James và cộng sự, 2023](https://link.springer.com/book/10.1007/978-3-031-38747-0) · [Hoerl và Kennard, 1970](https://doi.org/10.1080/00401706.1970.10488634) · [Breiman, 2001](https://doi.org/10.1023/A:1010933404324)
- Tài liệu EDA và hướng dẫn thư viện dùng cho các kỹ thuật đã thực hiện. [NIST EDA](https://www.itl.nist.gov/div898/handbook/eda/section1/eda11.htm) · [scikit-learn CV](https://scikit-learn.org/1.9/modules/cross_validation.html) · [Chỉ số hồi quy](https://scikit-learn.org/1.9/modules/model_evaluation.html#regression-metrics) · [Độ quan trọng hoán vị](https://scikit-learn.org/1.9/modules/permutation_importance.html)

## Nghiệm thu

- So vị trí trang 2, mục lục, tiêu đề các chương và số trang nội dung. Mẫu rút gọn ghi bố cục gốc không có mục lục. Bản chỉnh sửa bổ sung mục lục và trang nhận xét theo yêu cầu của người làm đồ án, nên đối chiếu thông báo lớp khi chọn bản nộp.
- So bảng/hình với CSV thật và các cỡ mẫu của train, validation, test. Kiểm đơn vị ở tiêu đề, chú thích và câu nhận xét.
- Rà trích dẫn và nguồn của mọi bảng/hình. Tách phụ lục minh chứng khỏi danh mục tài liệu tham khảo.
- Giữ nguyên gói tài liệu tuần 10 để truy vết. Bản chỉnh sửa là một tệp riêng. Ô Ngành trên bìa cần điền theo thông tin học vụ đã xác nhận.
