# Tổng kết tuần 3 · Phân tích khám phá giá thuê phòng trọ tại TP.HCM

Tuần 3 đã hoàn thành phân tích khám phá trên **8.098 tin train thuộc 7.774 nhóm** của phiên bản `DS111-W02-v1`. Kaggle đóng góp 4.120 tin và Phongtro123 đóng góp 3.978 tin. Tập test gồm 2.021 tin được dành cho đánh giá cuối ở tuần 7. Mẫu Phongtro123 40 dòng giữ riêng với trạng thái `pilot_only` để tham chiếu kết quả thử kỹ thuật. [Hồ sơ phiên bản](phien_ban_du_lieu.md) · [Danh mục nguồn](danh_muc_nguon_du_lieu.csv)

## Công việc đã hoàn thành

| Ngày | Kết quả | Tệp đối chiếu |
| --- | --- | --- |
| 1 | Đối chiếu đủ mã tin train. Cả hai nguồn có đầy đủ giá, diện tích và khu vực cấp quận/huyện. | [Bảng chất lượng dữ liệu](eda_chat_luong.csv) |
| 2 | Thống kê phân bố giá, diện tích, giá/m² và năm đăng theo nguồn. | [Bảng tổng quan](eda_tong_quan.csv) · [Biểu đồ phân bố giá](figures/gia_phan_bo.png) |
| 3 | Tính giá trung vị và giá/m² theo khu vực. Đánh dấu 5 nhóm dưới 30 tin trong 46 nhóm nguồn–khu vực. | [Bảng khu vực](eda_theo_khu_vuc.csv) · [Biểu đồ khu vực](figures/gia_theo_khu_vuc.png) |
| 4 | Tính tương quan Spearman, so sánh giá/m² theo bốn nhóm diện tích và đếm độ phủ của 10 nhóm từ khóa tiện nghi. | [Bảng tương quan](eda_quan_he.csv) · [Biểu đồ giá/m²](figures/gia_m2_theo_nhom_dien_tich.png) · [Bảng tiện nghi](eda_tien_nghi.csv) |
| 5 | Chạy lại 10 ô mã. Kiểm tra SHA-256 của hai tệp đầu vào và xác nhận lần chạy tái tạo đúng 7 bảng CSV và 4 biểu đồ PNG. | [Notebook đã chạy](../notebooks/phan_tich_kham_pha.ipynb) · [Nhận xét EDA và cách tái lập](nhan_xet_eda.md) |

## Phát hiện chính

| Chỉ số trên tập train | Kaggle | Phongtro123 |
| --- | ---: | ---: |
| Giá thuê rao trung vị | 3,00 triệu đồng/tháng | 3,90 triệu đồng/tháng |
| Khoảng P25–P75 của giá thuê | 2,10–3,80 triệu đồng/tháng | 3,00–5,00 triệu đồng/tháng |
| Diện tích trung vị | 20 m² | 25 m² |
| Trung vị giá trên mỗi m² | 137.500 đồng/m²/tháng | Khoảng 155.556 đồng/m²/tháng |
| Spearman giữa diện tích và giá tháng | +0,529 | +0,615 |

- **Khu vực:** Trong các nhóm có ít nhất 30 tin, Quận 1 và Phú Nhuận đồng hạng cao nhất trên Kaggle với **4,00 triệu đồng/tháng** (148 và 215 tin). Phú Nhuận cao nhất trên Phongtro123 với **5,50 triệu đồng/tháng** (222 tin). [Bảng khu vực](eda_theo_khu_vuc.csv)
- **Diện tích:** Phòng rộng hơn có xu hướng được rao với giá tháng cao hơn. Trung vị giá/m² giảm qua bốn nhóm diện tích ở cả hai nguồn. Khi diễn giải kết quả theo m², cần tính đến việc diện tích là mẫu số của chỉ số này. [Biểu đồ phân tán](figures/gia_theo_dien_tich.png) · [Bảng theo nhóm diện tích](eda_theo_nhom_dien_tich.csv)
- **Tiện nghi:** Trong 3.978 tin Phongtro123, **40,85%** có nhắc nội thất và **24,23%** có nhắc gác lửng. Từ khóa có thể nằm trong câu phủ định và ô trống nghĩa là chưa rõ. Mười trường tiện nghi của Kaggle đều chưa có thông tin trong bản chuẩn hóa. [Bảng tiện nghi](eda_tien_nghi.csv)

Các con số mô tả **giá rao trong từng mẫu**. Kaggle có ngày đăng trong giai đoạn 2015–2022, còn 76 tin chưa rõ ngày và kỳ tính giá theo tháng là giả định của bộ chuẩn hóa. Phongtro123 có ngày đăng trong giai đoạn 2025–2026 và giá được ghi theo tháng. Chênh lệch giữa hai nguồn cần được đọc cùng thời kỳ và cách chọn tin. [Bảng theo năm](eda_theo_nam.csv) · [Từ điển dữ liệu](tu_dien_du_lieu.csv)

## Bàn giao tuần 4

Đề xuất lấy **`area_m2` và `district`** làm bộ đặc trưng tối thiểu vì cả hai trường đều đầy đủ trên 8.098 tin. Phường/xã có thể thử trên Kaggle, từ khóa tiện nghi có thể thử trên Phongtro123, và ngày đăng chỉ nên thử khi thông tin tương ứng có sẵn lúc dự đoán. Giữ `price_vnd` làm nhãn theo VND/tháng, dùng giá/m² cho phân tích mô tả và giữ `group_id` để chia các fold. [Nhận xét EDA và căn cứ chọn đặc trưng](nhan_xet_eda.md) · [Kế hoạch tuần 4](../docs/ke-hoach/ky-thuat-dac-trung.md)
