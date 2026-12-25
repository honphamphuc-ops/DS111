# Tổng kết tuần 7 · Đánh giá cuối mô hình dự đoán giá thuê

Tuần 7 đã đánh giá Random Forest, Ridge và mốc trung vị khu vực trên cùng **2.021 tin test thuộc 1.944 nhóm** của `DS111-W02-v1`. Tập test gồm 1.020 tin Kaggle và 1.001 tin Phongtro123. **Random Forest đạt MAE thấp nhất, 681.234 đồng/tháng**, giảm 25,8% so với mốc trung vị. Cấu hình dùng 200 cây, độ sâu tối đa 16, ít nhất 5 mẫu mỗi lá và seed 42, đã được chọn bằng kiểm định chéo ở tuần 5. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Hồ sơ mô hình](../data/processed/models/model_config.json)

## Công việc đã hoàn thành

| Ngày | Kết quả | Tệp đối chiếu |
| --- | --- | --- |
| 1 | Nạp ba phương pháp đã khớp trên train, đối chiếu mã tin và tạo 6.063 dự đoán trên test. | [Dự đoán test](../data/processed/test_predictions.csv) |
| 2 | Tính MAE, RMSE, R² và phần dư trung bình. Đối chiếu với kết quả CV tuần 5. | [Báo cáo ngày 1–2](du_doan_va_tinh_diem_test.md) · [Điểm test](ket_qua_test.csv) |
| 3 | Tính sai số theo nguồn, khu vực và nhóm giá. Vẽ giá rao so với dự đoán và biểu đồ phần dư. | [Sai số theo nhóm](sai_so_theo_nhom.csv) · [Giá rao và dự đoán](figures/thuc_te_vs_du_doan.png) · [Phần dư](figures/phan_du.png) |
| 4 | Rà 5 ca dự đoán thấp và 5 ca dự đoán cao nhất theo phần dư của Random Forest. Đối chiếu giá, diện tích, khu vực với hồ sơ nguồn lưu. | [Báo cáo ngày 3–4](phan_tich_va_ra_soat_sai_so_test.md) · [Bảng rà 10 ca](ra_soat_sai_so_test.csv) |
| 5 | Chạy lại notebook, trả lời ba câu hỏi nghiên cứu và chốt tệp dùng cho báo cáo và slide. | [Notebook đã chạy](../notebooks/danh_gia_mo_hinh.ipynb) · [Kết luận và hạn chế](ket_luan_va_han_che.md) |

## Kết quả đánh giá

| Phương pháp | MAE (đồng/tháng) | RMSE (đồng/tháng) | R² |
| --- | ---: | ---: | ---: |
| Random Forest | **681.234** | **928.908** | **0,526** |
| Ridge | 724.261 | 980.394 | 0,472 |
| Trung vị khu vực | 917.625 | 1.195.031 | 0,215 |

Random Forest giảm MAE **43.026 đồng/tháng** so với Ridge. Sai số của Random Forest cao ở hai đầu dải giá. Nhóm dưới 2,5 triệu đồng/tháng có MAE **860.047 đồng/tháng** (407 tin) và nhóm từ 4,5 triệu trở lên có MAE **857.206 đồng/tháng** (518 tin). Trung bình mô hình dự đoán cao hơn giá rao ở nhóm thứ nhất và thấp hơn ở nhóm thứ hai. Quận 8 có MAE **851.794 đồng/tháng** trên 77 tin, cao nhất trong các khu vực có từ 30 tin. Củ Chi có MAE **2.401.776 đồng/tháng** với 6 tin và được đánh dấu nhóm ít mẫu. [Điểm test](ket_qua_test.csv) · [Bảng theo nhóm](sai_so_theo_nhom.csv)

Các số liệu trên phản ánh giá rao trong hai mẫu đã thu. Kaggle và Phongtro123 có thời kỳ đăng khác nhau, kỳ tháng của Kaggle được giả định khi chuẩn hóa, và mô hình dùng hai đầu vào gồm diện tích và khu vực. Dấu hiệu tiện nghi giúp mô tả tin đăng trong phạm vi độ phủ của từng nguồn. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Kết luận ba câu hỏi nghiên cứu](ket_luan_va_han_che.md)

## Kiểm tra lại và bàn giao

Chạy lại đủ **8 ô mã** trên bản sao tái tạo đúng SHA-256 của **4 bảng CSV và 2 biểu đồ PNG**. Đã tính lại MAE, RMSE và R² từ 6.063 dự đoán, đối chiếu 90 dòng sai số theo nhóm và kiểm thứ tự của 10 ca rà nguồn. Số nhóm giao giữa train và test bằng 0. [Notebook và kết quả chạy](../notebooks/danh_gia_mo_hinh.ipynb)

Tuần 8 dùng bảng điểm test, báo cáo kết luận và biểu đồ đã đối soát để hoàn thiện PDF và slide. Số liệu trên báo cáo dùng VND/tháng, với MAE và RMSE làm tròn đến đồng, R² đến ba chữ số thập phân và tỷ lệ giảm MAE đến một chữ số thập phân. [Danh sách tệp bàn giao](ket_luan_va_han_che.md#đối-soát-ngày-5-và-bàn-giao-tuần-8) · [Kế hoạch tuần 8](../docs/ke-hoach/bao-cao-va-thuyet-trinh.md)
