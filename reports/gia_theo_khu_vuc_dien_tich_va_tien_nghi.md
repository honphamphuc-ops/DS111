# Tuần 3 · Giá theo khu vực, diện tích và tiện nghi

Phân tích **8.098 tin train** của phiên bản `DS111-W02-v1`, gồm 4.120 tin Kaggle và 3.978 tin Phongtro123. Các thống kê được tính theo từng tin và tách theo nguồn. Số nhóm `group_id` đi kèm giúp đối chiếu các tin thuộc cùng nhóm. [Notebook EDA](../notebooks/phan_tich_kham_pha.ipynb) · [Báo cáo ngày 1–2](kiem_tra_train_va_phan_bo_gia.md)

## Ngày 3 · Giá theo khu vực

Mỗi nguồn có **23 khu vực** theo nhãn đã chuẩn hóa. Bảng thống kê gồm số tin, số nhóm, trung vị giá rao, trung vị giá/m² và khoảng P25–P75 của giá. Biểu đồ dùng cùng thang giá, ghi số tin cạnh từng cột và tô xám các khu vực có dưới 30 tin. Hai nhãn `Quận Thủ Đức` và `Thủ Đức (nhãn Phongtro123)` được giữ theo từng nguồn. [Bảng đầy đủ theo khu vực](eda_theo_khu_vuc.csv) · [Biểu đồ theo khu vực](figures/gia_theo_khu_vuc.png)

| Nguồn | Khu vực dẫn đầu trong các nhóm có từ 30 tin | Số tin | Giá trung vị (triệu đồng/tháng) | P25–P75 (triệu đồng/tháng) |
| --- | --- | ---: | ---: | ---: |
| Kaggle | Quận 1 | 148 | 4,00 | 3,15–5,00 |
| Kaggle | Quận Phú Nhuận | 215 | 4,00 | 3,00–5,00 |
| Phongtro123 | Quận Phú Nhuận | 222 | 5,50 | 4,20–5,80 |

Phongtro123 có Quận 1 ở mức 5,45 triệu đồng/tháng (126 tin) và Bình Thạnh ở mức 5,30 triệu đồng/tháng (741 tin). Năm nhóm dưới 30 tin gồm Củ Chi của Kaggle (18 tin) và Quận 4 (28), Nhà Bè (23), Hóc Môn (22), Củ Chi (2) của Phongtro123. Các nguồn có thời kỳ đăng tin và cách thu thập khác nhau, nên các mức giá trên mô tả từng mẫu. [Bảng theo khu vực](eda_theo_khu_vuc.csv) · [Bảng theo năm](eda_theo_nam.csv)

## Ngày 4 · Diện tích và giá thuê

| Nguồn | Số tin | Spearman diện tích–giá thuê | Spearman diện tích–giá/m² |
| --- | ---: | ---: | ---: |
| Kaggle | 4.120 | +0,529 | −0,293 |
| Phongtro123 | 3.978 | +0,615 | −0,319 |

Phòng rộng hơn có xu hướng được rao với giá tháng cao hơn trong cả hai mẫu. Biểu đồ phân tán vẽ đủ 8.098 tin, trong đó các tin có cùng giá và diện tích có thể chồng lên nhau. Hệ số với giá/m² mang dấu âm và cần được đọc cùng công thức vì diện tích đồng thời là mẫu số của giá/m². Các hệ số được dùng để mô tả quan hệ trong mẫu. [Bảng hệ số Spearman](eda_quan_he.csv) · [Biểu đồ diện tích và giá](figures/gia_theo_dien_tich.png)

| Nhóm diện tích (m²) | Tin Kaggle | Kaggle (nghìn đồng/m²/tháng) | Tin Phongtro123 | Phongtro123 (nghìn đồng/m²/tháng) |
| --- | ---: | ---: | ---: | ---: |
| [8, 15) | 496 | 166,7 | 201 | 183,3 |
| [15, 25) | 1.952 | 145,0 | 1.313 | 168,8 |
| [25, 40) | 1.515 | 128,0 | 2.175 | 152,0 |
| [40, 80] | 157 | 91,7 | 289 | 125,0 |

Các cột đơn giá trong bảng là trung vị của giá/m² tính trên từng tin. Trung vị giảm qua bốn nhóm diện tích ở cả hai nguồn. Mọi tin train thuộc đúng một khoảng, bao gồm các tin có diện tích đúng 80 m² ở nhóm cuối. [Bảng theo nhóm diện tích](eda_theo_nhom_dien_tich.csv) · [Biểu đồ giá/m²](figures/gia_m2_theo_nhom_dien_tich.png)

## Ngày 4 · Độ phủ từ khóa tiện nghi

| Dấu hiệu trong tin Phongtro123 | Số tin có nhắc | Tỷ lệ trên 3.978 tin | Số tin chưa rõ |
| --- | ---: | ---: | ---: |
| Nội thất | 1.625 | 40,85% | 2.353 |
| Gác lửng | 964 | 24,23% | 3.014 |
| Ban công | 767 | 19,28% | 3.211 |
| Máy lạnh | 667 | 16,77% | 3.311 |

Từ khóa lấy từ tiêu đề hoặc mô tả ngắn và có thể xuất hiện trong câu phủ định. Một tin có thể nhắc nhiều tiện nghi. Ô trống nghĩa là chưa rõ. Bản chuẩn hóa của Kaggle có 4.120 ô chưa rõ ở mỗi trường, nên cột tỷ lệ có nhắc của Kaggle để trống. [Bảng đầy đủ cho 10 trường tiện nghi](eda_tien_nghi.csv)
