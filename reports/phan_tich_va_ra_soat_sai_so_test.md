# Tuần 7 · Ngày 3–4 · Phân tích và rà soát sai số test

Trên 2.021 tin test, Random Forest có sai số lớn hơn ở hai đầu dải giá. Nhóm dưới 2,5 triệu đồng/tháng có MAE **860.047 đồng/tháng** và nhóm từ 4,5 triệu trở lên có MAE **857.206 đồng/tháng**. Đã rà 10 ca sai lệch lớn nhất theo hai chiều và đối chiếu giá, diện tích, khu vực với hồ sơ nguồn đã lưu. [Sai số theo nhóm](sai_so_theo_nhom.csv) · [Bảng rà soát 10 ca](ra_soat_sai_so_test.csv) · [Notebook](../notebooks/danh_gia_mo_hinh.ipynb)

## Ngày 3 · Sai số theo nguồn, khu vực và nhóm giá

Tính MAE và phần dư trung bình cho cả ba phương pháp theo từng nguồn, khu vực và nhóm giá. Mỗi cách nhóm của mỗi phương pháp cộng lại đúng 2.021 tin. Nhóm giá được gán từ giá rao thực, dùng ba phân vị train làm ngưỡng. Giá đúng ngưỡng thuộc nhóm phía trên. Phần dư bằng giá rao trừ giá dự đoán. [Bảng kết quả đầy đủ](sai_so_theo_nhom.csv)

| Nhóm giá rao | Tin test | MAE Random Forest (đồng/tháng) | Phần dư trung bình (đồng/tháng) |
| --- | ---: | ---: | ---: |
| Dưới 2,5 triệu | 407 | 860.047 | −812.739 |
| 2,5 đến dưới 3,5 triệu | 588 | 517.677 | −288.084 |
| 3,5 đến dưới 4,5 triệu | 508 | 547.851 | +157.105 |
| Từ 4,5 triệu | 518 | 857.206 | +758.428 |

Random Forest dự đoán cao hơn giá rao trung bình ở hai nhóm giá thấp và dự đoán thấp hơn ở hai nhóm giá cao. Trên Kaggle, MAE là **747.289 đồng/tháng** và phần dư trung bình **−230.964 đồng/tháng** với 1.020 tin. Trên Phongtro123, các giá trị tương ứng là **613.926 đồng/tháng** và **+207.873 đồng/tháng** với 1.001 tin. Các số liệu phản ánh hai mẫu test đã thu, có thời kỳ đăng và cách thu thập khác nhau. [Kết quả theo nguồn](sai_so_theo_nhom.csv) · [Hồ sơ dữ liệu](phien_ban_du_lieu.md)

Trong các khu vực có từ 30 tin, Random Forest có MAE cao nhất ở **Quận 8** với **851.794 đồng/tháng** trên 77 tin. Củ Chi có MAE **2.401.776 đồng/tháng** với 6 tin và được gắn cờ nhóm ít mẫu. Hóc Môn (28 tin) và Nhà Bè (22 tin) cũng được gắn cờ. [Bảng khu vực](sai_so_theo_nhom.csv)

Mỗi khung trên hai biểu đồ có đủ 2.021 điểm. Hình giá rao so với giá dự đoán dùng đường chuẩn `y=x`. Hình phần dư dùng mốc 0, với điểm phía trên biểu thị dự đoán thấp hơn giá rao. [Giá rao và dự đoán](figures/thuc_te_vs_du_doan.png) · [Biểu đồ phần dư](figures/phan_du.png)

## Ngày 4 · Rà các trường hợp có sai số lớn

Chọn 5 ca có phần dư dương lớn nhất và 5 ca có phần dư âm nhỏ nhất của Random Forest. Giá, diện tích và khu vực của cả **10 ca** khớp với trường tương ứng trong hồ sơ lưu, gồm 8 dòng CSV gốc Kaggle và 2 checkpoint Phongtro123. Bảng rà giữ biệt danh, thông tin giá và cỡ mẫu train hỗ trợ cho từng ca. [Bảng rà 10 ca](ra_soat_sai_so_test.csv)

| Ca | Khu vực | Diện tích | Giá rao | Dự đoán | Phần dư |
| --- | --- | ---: | ---: | ---: | ---: |
| T1 · Dự đoán thấp nhất so với giá rao | Huyện Củ Chi | 20 m² | 10.000.000 | 2.749.221 | +7.250.779 |
| C1 · Dự đoán cao nhất so với giá rao | Quận 1 | 40 m² | 900.000 | 6.934.771 | −6.034.771 |

Giá và phần dư trong bảng tính theo đồng/tháng. Ca T1 nằm ở Củ Chi, nơi tập train có **20 tin** và **0 tin** trong nhóm từ 4,5 triệu đồng/tháng. Ca C1 nằm ở Quận 1, nơi tập train có **274 tin**, gồm **14 tin** dưới 2,5 triệu đồng/tháng. Hai ca cho thấy cần đọc sai số cùng với độ phủ của khu vực và nhóm giá. [Cỡ mẫu train theo ca](ra_soat_sai_so_test.csv)

Tiêu đề Kaggle của C3 có dấu hiệu giảm 300 nghìn đồng, còn C4 có cụm “giá từ”. Giá lưu của hai ca khớp cột giá gốc, và cách giá tiêu đề ứng vào phòng cụ thể vẫn chưa xác minh. Với Phongtro123, checkpoint cho phép đối chiếu trường cấu trúc và dấu hiệu tiện nghi. Ngữ cảnh còn thiếu vì checkpoint không lưu nội dung tin. Những dấu hiệu này dùng để mô tả giới hạn dữ liệu và đọc các giá trị ngoại lệ. [Bảng rà soát](ra_soat_sai_so_test.csv) · [Rà tiện nghi tuần 4](tong_ket_ky_thuat_dac_trung.md)
