# Tuần 6 · Giải thích mô hình dự đoán giá thuê phòng trọ

Random Forest dựa vào **diện tích** nhiều hơn **khu vực** trên cả 5 fold validation. Hoán vị diện tích làm MAE tăng trung bình **427.715 đồng/tháng**. Hoán vị khu vực làm MAE tăng **301.075 đồng/tháng**. MAE gốc của mô hình là **681.213 đồng/tháng** qua 5 fold với 8.098 tin thuộc 7.774 nhóm. [Bảng độ quan trọng theo fold](do_quan_trong_dac_trung.csv) · [Notebook đã chạy](../notebooks/giai_thich_mo_hinh.ipynb)

## Ngày 3 · Tổng hợp độ quan trọng

Mô hình được giải thích là Random Forest 200 cây, độ sâu tối đa 16, tối thiểu 5 mẫu mỗi lá và seed 42. Mỗi pipeline được khớp trên phần huấn luyện của fold tương ứng. Mỗi cột được hoán vị riêng trên validation 10 lần trước khi mã hóa one-hot. Phép đo giữ giá rao và cột còn lại theo đúng dòng, rồi tính MAE sau hoán vị trừ MAE gốc. [Báo cáo ngày 1–2](tai_tao_mo_hinh_va_do_do_quan_trong.md) · [Cấu hình tuần 5](../data/processed/models/model_config.json)

| Đặc trưng | Mức tăng MAE trung bình (đồng/tháng) | Độ lệch chuẩn giữa các fold (đồng/tháng) | Khoảng trung bình từng fold (đồng/tháng) |
| --- | ---: | ---: | ---: |
| Diện tích `area_m2` | 427.715 | 7.137 | 418.149–436.369 |
| Khu vực `district` | 301.075 | 7.220 | 288.476–305.753 |

Biểu đồ dùng trung bình với trọng số bằng nhau qua 5 fold. Thanh sai số biểu thị một độ lệch chuẩn mẫu giữa năm giá trị trung bình. Cột độ lệch chuẩn trong CSV mô tả 10 lần hoán vị bên trong từng fold. [Bảng CSV](do_quan_trong_dac_trung.csv)

![Mức tăng MAE của Random Forest khi hoán vị diện tích hoặc khu vực trên 5 fold](figures/do_quan_trong_dac_trung.png)

## Ngày 4 · Ba ví dụ dự đoán ẩn danh

Chọn ba tin có diện tích gần các phân vị 25%, 50% và 75% của tập train, tương ứng 19, 25 và 30 m², với ba khu vực và fold khác nhau. Giá dự đoán gốc dùng mô hình của fold chứa tin đó trong validation. Các giá và mức chênh trong bảng tính theo đồng/tháng, làm tròn đến đồng. Phần dư bằng giá rao trừ giá dự đoán gốc. [Notebook chọn ví dụ](../notebooks/giai_thich_mo_hinh.ipynb)

| Ví dụ | Fold | Khu vực gốc | Diện tích gốc | Giá rao | Dự đoán gốc | Phần dư |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| A | 4 | Quận 4 | 19 m² | 3.000.000 | 3.193.462 | −193.462 |
| B | 2 | Quận 7 | 25 m² | 3.700.000 | 3.608.409 | +91.591 |
| C | 5 | Quận Phú Nhuận | 30 m² | 3.500.000 | 5.200.069 | −1.700.069 |

| Ví dụ | Đầu vào thay đổi | Số tin có tổ hợp mới trong phần huấn luyện của fold | Dự đoán mới | Chênh so với dự đoán gốc |
| --- | --- | ---: | ---: | ---: |
| A | Tăng từ 19 lên 24 m² ở Quận 4 | 7 | 3.396.414 | +202.952 |
| B | Đổi Quận 7 sang Bình Thạnh, giữ 25 m² | 119 | 4.312.194 | +703.785 |
| C | Tăng từ 30 lên 35 m² ở Phú Nhuận | 33 | 5.512.306 | +312.237 |

Hai ví dụ tăng cùng 5 m² cho mức tăng dự đoán khác nhau. Ví dụ B cho thấy thay đổi dự đoán khi chỉ đổi khu vực ở diện tích 25 m². Mức chênh trong mỗi kịch bản mô tả phản ứng của mô hình với đầu vào giả định, còn giá rao chỉ thuộc về tin gốc. [Notebook và dự đoán theo fold](../notebooks/giai_thich_mo_hinh.ipynb)

## Ngày 5 · Đối soát và bàn giao

Notebook đối chiếu **100 lượt hoán vị**, 10 dòng CSV, biểu đồ và phép trừ trong ba ví dụ. Chạy lại 7 ô mã trên bản sao tái tạo đúng SHA-256 của CSV và PNG, cùng số liệu đã lưu cho ba ví dụ. [Notebook đã chạy](../notebooks/giai_thich_mo_hinh.ipynb)

Đã kiểm SHA-256 của ba mô hình tuần 5 theo hồ sơ cấu hình. Tuần 7 dùng các pipeline và bảng trung vị đã khớp trên toàn bộ 8.098 tin train để đánh giá trên 2.021 tin test. [Cấu hình và mã băm](../data/processed/models/model_config.json) · [Mốc trung vị](../data/processed/models/district_median.json) · [Ridge](../data/processed/models/ridge.joblib) · [Random Forest](../data/processed/models/random_forest.joblib)

Diện tích và khu vực có thể đi cùng nhau trong mẫu, nên hoán vị có thể tạo tổ hợp hiếm. Các fold đã được dùng để chọn mô hình ở tuần 5. Kết quả tuần 6 mô tả hành vi của cấu hình trên các mẫu tin đã thu. Kaggle và Phongtro123 có thời kỳ đăng khác nhau, tiện nghi chưa được xác nhận đầy đủ và mục tiêu là giá rao. [Tổng kết EDA](tong_ket_phan_tich_kham_pha.md) · [Kế hoạch đánh giá cuối](../docs/ke-hoach/danh-gia-va-ket-luan.md)
