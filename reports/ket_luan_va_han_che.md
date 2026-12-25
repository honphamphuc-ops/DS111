# Tuần 7 · Kết luận đánh giá và hạn chế

Random Forest đã chọn ở tuần 5 đạt **MAE 681.234 đồng/tháng** trên **2.021 tin test thuộc 1.944 nhóm**. Đây là MAE thấp nhất trong ba phương pháp đã chốt, giảm **25,8%** so với mốc trung vị khu vực. Kết quả dùng bộ dữ liệu `DS111-W02-v1` gồm 8.098 tin train và 2.021 tin test. Cả ba phương pháp được khớp trên train và chấm trên cùng tập test. [Bảng điểm test](ket_qua_test.csv) · [Hồ sơ phiên bản](phien_ban_du_lieu.md)

## 1. Giá thuê trung vị và giá trên mỗi m² khác nhau thế nào giữa các khu vực?

Trên tập train, Quận 1 và Phú Nhuận cùng có giá rao trung vị **4,00 triệu đồng/tháng** trong mẫu Kaggle. Trong mẫu Phongtro123, Phú Nhuận đạt **5,50 triệu đồng/tháng** và Quận 1 đạt **5,45 triệu đồng/tháng**. Thứ hạng theo giá/m² có thể khác thứ hạng theo giá tháng. Chẳng hạn trên Phongtro123, Phú Nhuận có giá tháng trung vị cao hơn Quận 1, trong khi Quận 1 có giá/m² trung vị cao hơn. Giá/m² được tính theo từng tin rồi lấy trung vị. [Bảng EDA theo khu vực](eda_theo_khu_vuc.csv) · [Biểu đồ khu vực](figures/gia_theo_khu_vuc.png)

| Nguồn train | Khu vực | Số tin | Giá tháng trung vị (triệu đồng/tháng) | Giá/m² trung vị (đồng/m²/tháng) |
| --- | --- | ---: | ---: | ---: |
| Kaggle | Quận 1 | 148 | 4,00 | 174.342 |
| Kaggle | Phú Nhuận | 215 | 4,00 | 172.000 |
| Phongtro123 | Quận 1 | 126 | 5,45 | 192.154 |
| Phongtro123 | Phú Nhuận | 222 | 5,50 | 168.571 |

## 2. Diện tích, vị trí và tiện nghi liên hệ thế nào với giá rao?

Phòng rộng hơn có xu hướng được rao với giá tháng cao hơn trong cả hai mẫu. Hệ số Spearman giữa diện tích và giá tháng là **+0,529** ở Kaggle (4.120 tin train) và **+0,615** ở Phongtro123 (3.978 tin train). Trung vị giá/m² giảm qua bốn nhóm diện tích ở cả hai nguồn. Khi đọc chỉ số này, diện tích đồng thời là mẫu số của giá/m². [Bảng tương quan](eda_quan_he.csv) · [Giá/m² theo nhóm diện tích](eda_theo_nhom_dien_tich.csv)

Random Forest dùng diện tích và khu vực. Trên 5 fold validation, hoán vị diện tích làm MAE tăng trung bình **427.715 đồng/tháng**, còn hoán vị khu vực làm tăng **301.075 đồng/tháng**. Diện tích đứng đầu ở cả 5 fold theo phép đo này. Mức tăng MAE đo độ phụ thuộc của mô hình trên mẫu validation. Các kịch bản thay đổi một đầu vào minh họa phản ứng dự đoán trong từng trường hợp. [Biểu đồ độ quan trọng](figures/do_quan_trong_dac_trung.png) · [Báo cáo giải thích](giai_thich_mo_hinh.md)

Với tiện nghi, có **667/3.978** tin train Phongtro123 nhắc máy lạnh (16,77%), **964** tin nhắc gác lửng (24,23%) và **249** tin nhắc WC riêng (6,26%). Ô trống nghĩa là chưa rõ, và từ khóa có thể xuất hiện trong câu phủ định. Các trường tiện nghi của Kaggle chưa có dữ liệu trong bảng chuẩn hóa. Vì vậy phần tiện nghi mô tả độ phủ từ khóa theo nguồn. Mô hình đánh giá ở đây dùng hai đầu vào chung có đủ quan sát. [Bảng tiện nghi](eda_tien_nghi.csv) · [Bàn giao đặc trưng](ban_giao_dac_trung.md)

## 3. Mô hình nào ước lượng giá sát nhất trên tập test?

| Mô hình | Tin test | MAE (đồng/tháng) | RMSE (đồng/tháng) | R² |
| --- | ---: | ---: | ---: | ---: |
| Random Forest | 2.021 | **681.234** | **928.908** | **0,526** |
| Ridge | 2.021 | 724.261 | 980.394 | 0,472 |
| Trung vị khu vực | 2.021 | 917.625 | 1.195.031 | 0,215 |

Random Forest có MAE thấp hơn Ridge **43.026 đồng/tháng**. MAE kiểm định chéo của cấu hình này là **681.213 đồng/tháng**, tính trung bình qua năm fold train. Điểm test được tính trên toàn bộ tập giữ riêng. Cấu hình dùng 200 cây, độ sâu tối đa 16, ít nhất 5 mẫu mỗi lá và seed 42. [Điểm test](ket_qua_test.csv) · [Kết quả chọn theo CV](lua_chon_mo_hinh.md) · [Hồ sơ cấu hình](../data/processed/models/model_config.json)

Sai số Random Forest cao ở hai đầu dải giá. Với nhóm dưới 2,5 triệu đồng/tháng (407 tin), MAE là **860.047 đồng/tháng** và mô hình dự đoán cao hơn giá rao trung bình. Với nhóm từ 4,5 triệu đồng/tháng (518 tin), MAE là **857.206 đồng/tháng** và mô hình dự đoán thấp hơn giá rao trung bình. Trong các khu vực có từ 30 tin, Quận 8 có MAE cao nhất, **851.794 đồng/tháng** trên 77 tin. Củ Chi có MAE **2.401.776 đồng/tháng** trên 6 tin và được đánh dấu nhóm ít mẫu. [Sai số theo nhóm](sai_so_theo_nhom.csv) · [Biểu đồ phần dư](figures/phan_du.png)

## Hạn chế cần giữ khi trình bày

- **Dữ liệu giá rao.** Phongtro123 ghi giá theo tháng, còn kỳ tháng của Kaggle là giả định chuẩn hóa. Mục tiêu đo giá trong tin đăng và có thể chịu ảnh hưởng của điều kiện rao như giá khởi điểm hoặc khuyến mãi. Rà soát 10 ca sai lệch lớn xác nhận giá, diện tích và khu vực khớp trường đã lưu. Ngữ cảnh của một số mức giá trong tiêu đề vẫn chưa xác minh. [Rà soát ca sai số](ra_soat_sai_so_test.csv) · [Từ điển dữ liệu](tu_dien_du_lieu.csv)
- **Thời kỳ và cách lấy mẫu.** Kaggle có ngày đăng đọc được trong giai đoạn 2015–2022. Phongtro123 gồm tin trong giai đoạn 2025–2026. Tập test giữ riêng theo `group_id` trong bộ tin đã thu và gồm cả hai nguồn. Phạm vi kết luận là mẫu này. Việc đánh giá khả năng dự đoán cho thời kỳ khác cần một tập kiểm tra theo thời gian phù hợp. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Thống kê theo năm](eda_theo_nam.csv)
- **Độ phủ địa lý và đặc trưng.** Ba khu vực test có dưới 30 tin. Diện tích và khu vực là hai đầu vào của mô hình. Tiện nghi và chất lượng phòng chỉ quan sát được một phần, nên các ca có cùng diện tích và khu vực vẫn có thể chênh giá rao lớn. Phép hoán vị cũng có thể tạo tổ hợp diện tích và khu vực hiếm. [Bảng theo nhóm](sai_so_theo_nhom.csv) · [Giải thích mô hình](giai_thich_mo_hinh.md)

## Đối soát ngày 5 và bàn giao tuần 8

Đã chạy lại **8 ô mã** trên bản sao và xác nhận **4 bảng CSV và 2 biểu đồ PNG** được tạo lại với cùng SHA-256. Notebook kiểm 6.063 dự đoán, 3 dòng điểm test, 90 dòng sai số theo nhóm, 10 ca rà nguồn, dấu phần dư và các ngưỡng 2,5, 3,5, 4,5 triệu đồng/tháng lấy từ train. [Notebook đã chạy](../notebooks/danh_gia_mo_hinh.ipynb)

| Nội dung dùng cho báo cáo và slide | Tệp ưu tiên |
| --- | --- |
| Cỡ mẫu, phiên bản và cách chia theo nhóm | [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Danh sách chia](../data/processed/split.csv) |
| Phát hiện EDA và giải thích hai đặc trưng | [Tổng kết EDA](tong_ket_phan_tich_kham_pha.md) · [Báo cáo giải thích](giai_thich_mo_hinh.md) |
| Điểm test cuối và bảng dùng để tính lại | [Điểm test](ket_qua_test.csv) · [6.063 dự đoán](../data/processed/test_predictions.csv) |
| Sai số theo nhóm, hình và ví dụ ẩn danh | [Sai số theo nhóm](sai_so_theo_nhom.csv) · [Giá rao so với dự đoán](figures/thuc_te_vs_du_doan.png) · [Phần dư](figures/phan_du.png) · [Bảng rà nguồn](ra_soat_sai_so_test.csv) |
| Cấu hình và cách chạy lại | [Hồ sơ cấu hình](../data/processed/models/model_config.json) · [Kế hoạch tuần 8](../docs/ke-hoach/bao-cao-va-thuyet-trinh.md) |

Bảng gốc giữ giá và sai số theo VND/tháng. Khi trình bày, làm tròn MAE và RMSE đến đồng, R² đến ba chữ số thập phân và tỷ lệ giảm MAE đến một chữ số thập phân. Ghi đơn vị ngay trên slide nếu quy đổi giá sang nghìn hoặc triệu đồng. Tính các mức chênh từ số chưa làm tròn.
