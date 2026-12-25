# Tuần 3 · Kiểm tra tập train và mô tả phân bố giá

Đã dùng **8.098 tin train** thuộc **7.774 nhóm** của phiên bản `DS111-W02-v1`. Notebook kiểm SHA-256 của dữ liệu sạch và danh sách chia, lấy các mã train rồi nối một-một theo `record_id` và `group_id`. [Notebook EDA](../notebooks/phan_tich_kham_pha.ipynb) · [Hồ sơ phiên bản](phien_ban_du_lieu.md)

## Ngày 1 · Chất lượng tập phân tích

| Nguồn | Tin train | Số nhóm | Thiếu ngày đăng | Thiếu phường/xã |
| --- | ---: | ---: | ---: | ---: |
| Kaggle | 4.120 | 3.796 | 76 (1,84%) | 16 (0,39%) |
| Phongtro123 | 3.978 | 3.978 | 0 | 3.978 (100%) |

Toàn bộ tập train có giá và diện tích hữu hạn, dương, và có nhãn khu vực cấp quận/huyện trong bộ chuẩn hóa. Dữ liệu Phongtro123 hiện có khu vực cấp quận/huyện và các dấu hiệu tiện nghi. Ô trống ở cột tiện nghi được tính là chưa rõ. [Bảng tỷ lệ thiếu theo nguồn và cột](eda_chat_luong.csv)

## Ngày 2 · Phân bố giá, diện tích và năm đăng

| Nguồn | Giá thuê trung vị | Khoảng P25–P75 của giá | Diện tích trung vị | Trung vị giá/m² |
| --- | ---: | ---: | ---: | ---: |
| Kaggle | 3,0 triệu đồng/tháng | 2,1–3,8 triệu đồng/tháng | 20 m² | 137.500 đồng/m²/tháng |
| Phongtro123 | 3,9 triệu đồng/tháng | 3,0–5,0 triệu đồng/tháng | 25 m² | khoảng 155.556 đồng/m²/tháng |

Giá/m² được tính cho từng tin rồi lấy trung vị. Biểu đồ dùng cùng trục và khoảng giá rộng 0,5 triệu đồng. Chiều cao cột là tỷ lệ tin của nguồn trong khoảng giá đó. [Bảng thống kê](eda_tong_quan.csv) · [Biểu đồ phân bố giá](figures/gia_phan_bo.png)

Kaggle có ngày đọc được từ 2015 đến 2022, gồm 1.672 tin năm 2022 và 76 tin nằm ở nhóm `unknown`. Phongtro123 có 813 tin năm 2025 và 3.165 tin năm 2026. Chênh lệch giá giữa hai mẫu cần được đọc cùng với giai đoạn, cách thu thập và quy ước giá theo tháng của từng nguồn. [Bảng theo năm đăng](eda_theo_nam.csv)

Tệp đầu ra được tạo từ notebook trong môi trường Matplotlib 3.11.2. Mẫu train và trường `price_per_m2` trong notebook là đầu vào cho so sánh theo khu vực ở ngày 3. [Kế hoạch tuần 3](../docs/ke-hoach/phan-tich-kham-pha.md)
