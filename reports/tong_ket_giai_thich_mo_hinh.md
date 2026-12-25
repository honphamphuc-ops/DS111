# Tổng kết tuần 6 · Giải thích mô hình dự đoán giá thuê phòng trọ

Tuần 6 tái tạo Random Forest của tuần 5 trên **5 fold**, đối chiếu đủ **8.098 dự đoán validation** thuộc **7.774 nhóm**, rồi đo độ quan trọng của diện tích và khu vực. Mô hình dùng 200 cây, độ sâu tối đa 16, tối thiểu 5 mẫu mỗi lá và seed 42. MAE gốc trung bình qua 5 fold là **681.213 đồng/tháng**. [Hồ sơ cấu hình](../data/processed/models/model_config.json) · [Notebook đã chạy](../notebooks/giai_thich_mo_hinh.ipynb)

## Công việc đã hoàn thành

| Ngày | Kết quả | Tệp đối chiếu |
| --- | --- | --- |
| 1 | Khớp lại mô hình trên phần huấn luyện của từng fold và đối chiếu giá thật, dự đoán và MAE với tuần 5. | [Báo cáo ngày 1–2](tai_tao_mo_hinh_va_do_do_quan_trong.md) · [Dự đoán ngoài fold](../data/processed/cv_predictions.csv) |
| 2 | Hoán vị lần lượt `area_m2` và `district`, mỗi cột 10 lần trên mỗi fold. Lưu 100 kết quả theo lần lặp trong notebook và 10 dòng thống kê theo fold trong CSV. | [Bảng độ quan trọng](do_quan_trong_dac_trung.csv) |
| 3 | Tổng hợp mức tăng MAE với trọng số bằng nhau giữa 5 fold. Vẽ biểu đồ với thanh sai số là độ lệch chuẩn mẫu giữa các fold. | [Biểu đồ](figures/do_quan_trong_dac_trung.png) |
| 4 | Chọn ba ví dụ ẩn danh. Mỗi kịch bản thay một đầu vào để tạo tổ hợp diện tích và khu vực đã xuất hiện trong phần huấn luyện của fold, rồi đo mức thay đổi dự đoán. | [Chi tiết ví dụ](giai_thich_mo_hinh.md#ngày-4--ba-ví-dụ-dự-đoán-ẩn-danh) |
| 5 | Kiểm lại số tin, số nhóm, thống kê hoán vị, biểu đồ và phép tính trong các ví dụ. Xác nhận tệp mô hình bàn giao khớp hồ sơ tuần 5. | [Báo cáo giải thích](giai_thich_mo_hinh.md) |

## Kết quả chính

| Đặc trưng được hoán vị | MAE tăng trung bình (đồng/tháng) | Độ lệch chuẩn giữa các fold (đồng/tháng) |
| --- | ---: | ---: |
| Diện tích `area_m2` | **427.715** | 7.137 |
| Khu vực `district` | **301.075** | 7.220 |

Diện tích đứng đầu ở cả 5 fold theo phép đo hoán vị. Trong các ví dụ, tăng 5 m² làm dự đoán tăng **202.952 đồng/tháng** ở Quận 4 và **312.237 đồng/tháng** ở Phú Nhuận. Với phòng 25 m², đổi khu vực từ Quận 7 sang Bình Thạnh làm dự đoán tăng **703.785 đồng/tháng**. Các mức chênh mô tả phản ứng của mô hình với từng đầu vào giả định. [Bảng độ quan trọng](do_quan_trong_dac_trung.csv) · [Báo cáo ví dụ](giai_thich_mo_hinh.md)

Phép hoán vị có thể tạo tổ hợp diện tích và khu vực hiếm. Các fold đã được dùng để chọn cấu hình ở tuần 5, nên kết quả giải thích phản ánh hành vi của mô hình trên mẫu validation. Giá mục tiêu là giá rao và hai nguồn Kaggle, Phongtro123 có thời kỳ đăng khác nhau. [Báo cáo giải thích](giai_thich_mo_hinh.md) · [Tổng kết EDA](tong_ket_phan_tich_kham_pha.md)

## Kiểm tra lại và bàn giao

Chạy lại đủ 7 ô mã trên bản sao cho cùng kết quả đã lưu và cùng SHA-256 của bảng CSV và biểu đồ PNG. Đã đối chiếu độc lập các thống kê từ 100 lượt hoán vị, kiểm giá dự đoán và mức chênh của cả ba ví dụ, xác nhận số nhóm giao giữa train và test bằng 0, và kiểm SHA-256 của ba mô hình bàn giao. [Notebook](../notebooks/giai_thich_mo_hinh.ipynb)

Tuần 7 nhận mô hình Random Forest đã chọn, cùng Ridge và mốc trung vị khu vực làm đối chứng. Cả ba đã khớp trên toàn bộ 8.098 tin train. Tập test 2.021 tin được dành cho đánh giá cuối trên cùng các mã tin. [Hồ sơ mô hình và SHA-256](../data/processed/models/model_config.json) · [Kế hoạch đánh giá tuần 7](../docs/ke-hoach/danh-gia-va-ket-luan.md)
