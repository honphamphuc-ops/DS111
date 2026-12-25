# Tuần 9 · Kết nối Power BI và dựng báo cáo tổng kết

[Kế hoạch các giai đoạn](./) · [Tuần 8 · Báo cáo và thuyết trình](bao-cao-va-thuyet-trinh.md) · [Tổng kết tuần 7](../../reports/tong_ket_danh_gia_mo_hinh.md)

[Báo cáo Power BI](../../reports/DS111_TongKet.pbix) · [Dự án nguồn Power BI](../../reports/DS111_TongKet.pbip) · [Hướng dẫn và kết quả đối chiếu](../../reports/huong_dan_powerbi.md)

**Mục tiêu** · Dựng báo cáo Power BI Desktop gồm các bảng về giá thuê theo khu vực, so sánh mô hình trên test và sai số theo nhóm. Người xem có thể lọc nguồn, khu vực, mô hình hoặc nhóm giá phù hợp với từng trang. Dùng dữ liệu DS111 đã chốt để số liệu trong Power BI đối chiếu được với báo cáo Python.

**Cách kết nối đề xuất** · Tạo hai tệp CSV đã chọn cột trong `data/processed/powerbi/`. Power BI Desktop nhập hai tệp qua Power Query và dùng tham số thư mục để đổi đường dẫn khi chuyển máy. Cách này dùng trực tiếp đầu ra hiện có của đồ án. [Microsoft Learn · Nhập Text/CSV](https://learn.microsoft.com/en-us/power-query/connectors/text-csv) · [Tham số Power Query](https://learn.microsoft.com/en-us/power-query/power-query-query-parameters)

## Lịch thực hiện

| Ngày | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| 1 · Chuẩn bị CSV | Dữ liệu sạch, tệp chia train/test, dự đoán test và điểm đối chiếu | Xuất hai bảng cho Power BI. Kiểm số dòng, khóa, nhóm giá và đơn vị. | `scripts/export_powerbi.py`, `data/processed/powerbi/train_eda.csv`, `data/processed/powerbi/test_predictions.csv`. |
| 2 · Kết nối và dựng mô hình | Hai CSV đã kiểm và Power BI Desktop | Nhập qua Power Query, tạo tham số thư mục, đặt kiểu cột và nối bảng lọc. | Bản làm việc `reports/DS111_TongKet.pbix` với mô hình dữ liệu. |
| 3 · Tạo bảng tổng kết | Mô hình dữ liệu, chỉ số EDA và test từ Python | Tạo các measure DAX cho số tin, giá trung vị, giá/m² và sai số. Đối chiếu tổng và nhóm mẫu. | Ba bảng tổng kết trong `.pbix`. |
| 4 · Dựng trang báo cáo | Bảng tổng kết và measure đã kiểm | Dựng các trang Giá theo khu vực, So sánh mô hình và Sai số theo nhóm. Kiểm tương tác bộ lọc. | Ba trang hoàn chỉnh trong `.pbix`. |
| 5 · Làm mới và nghiệm thu | `.pbix`, script xuất CSV, kết quả chuẩn | Tạo lại tệp từ dữ liệu đã chốt, đổi tham số thư mục để thử trên bản sao, làm mới và ghi cách tái lập. | `reports/DS111_TongKet.pbix`, `reports/huong_dan_powerbi.md`, bảng đối chiếu trong hướng dẫn. |

## Ngày 1 · Chuẩn bị dữ liệu kết nối

1. Dùng `rentals_clean.csv` và `split.csv` của `DS111-W02-v1`. Nối một-một theo `record_id` và kiểm `group_id`. Dùng `data/processed/test_predictions.csv` để lấy dự đoán của ba phương pháp. Đối chiếu giá thực với `price_vnd` của đúng mã test. [Hồ sơ dữ liệu](../../reports/phien_ban_du_lieu.md) · [Tệp dự đoán](../../data/processed/test_predictions.csv)
2. Xuất CSV UTF-8 với dấu phẩy phân cách cột và dấu chấm thập phân. Tạo khóa thay thế có thể tái tạo theo thứ tự mã đã sắp xếp. Giữ cùng `listing_key` và `group_key` cho ba dự đoán của một tin test. Các bảng nhập chỉ mang trường cần thiết cho tổng hợp và bộ lọc. Giữ quy ước khu vực, gồm hai nhãn Thủ Đức của bộ dữ liệu hiện tại.
3. Gán nhóm giá test từ giá rao thực theo ngưỡng tuần 7. Gắn `price_band_rank` từ 1 đến 4 cho **dưới 2,5**, **từ 2,5 đến dưới 3,5**, **từ 3,5 đến dưới 4,5** và **từ 4,5 triệu đồng/tháng trở lên**. Giá đúng ngưỡng thuộc nhóm phía trên. Giữ phần dư bằng giá rao trừ giá dự đoán. [Phân tích sai số tuần 7](../../reports/phan_tich_va_ra_soat_sai_so_test.md)

| Bảng CSV | Một dòng biểu thị | Cột chính | Số dòng dự kiến |
| --- | --- | --- | ---: |
| `train_eda.csv` | Một tin train | `listing_key`, `source`, `district`, `area_m2`, `price_vnd` | 8.098 |
| `test_predictions.csv` trong thư mục `powerbi/` | Một dự đoán của một phương pháp cho một tin test | `listing_key`, `group_key`, `model`, `source`, `district`, `price_band`, `price_band_rank`, `actual_vnd`, `predicted_vnd`, `residual_vnd` | 6.063 |

**Đầu ra đạt yêu cầu** · Bảng train có 8.098 khóa tin duy nhất. Bảng test có 2.021 khóa tin, 1.944 khóa nhóm và đúng ba dự đoán mỗi tin. Giá, khu vực và nguồn của mỗi tin test khớp giữa ba phương pháp. Chạy `scripts/export_powerbi.py` hai lần với cùng đầu vào cho cùng hai bảng xuất.

## Ngày 2 · Nhập CSV và tạo quan hệ

1. Trong Power BI Desktop, dùng **Get data → Text/CSV → Transform Data** để mở từng tệp trong Power Query. Tạo tham số văn bản `pDataFolder` trỏ tới `data/processed/powerbi` dưới thư mục dự án và dùng tham số này trong bước nguồn của cả hai truy vấn. Đặt tên hai bảng dữ liệu là `FactTrain` và `FactTest`. [Kết nối Text/CSV](https://learn.microsoft.com/en-us/power-query/connectors/text-csv) · [Quản lý tham số](https://learn.microsoft.com/en-us/power-query/power-query-query-parameters)
2. Đặt khóa và nhãn là Text, `price_band_rank` và giá rao nguyên VND là Whole Number, diện tích, dự đoán và phần dư là Decimal Number. Kiểm file origin UTF-8 và dùng **Using Locale** nếu môi trường đọc dấu chấm thập phân sai. Chọn riêng vài giá trị có phần thập phân để đối chiếu với CSV. [Kiểu và thiết lập vùng trong Power Query](https://learn.microsoft.com/en-us/power-query/data-types)
3. Tạo `DimSource` và `DimDistrict` từ danh sách giá trị duy nhất của cả hai bảng. Tạo `DimModel` và `DimPriceBand` cho `FactTest`, sắp nhóm giá theo `price_band_rank`. Đặt quan hệ một-nhiều và lọc một chiều từ bảng lọc đến bảng dữ liệu. Giữ khóa nội bộ khỏi danh sách trường hiển thị. [Mô hình hình sao trong Power BI](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

**Đầu ra đạt yêu cầu** · Mở Model view thấy hai bảng dữ liệu và các đường lọc đúng phạm vi. Bảng nguồn và khu vực lọc được cả train lẫn test. Bảng mô hình và nhóm giá lọc `FactTest`. Tiếng Việt đọc đúng và số dòng nhập lần lượt là 8.098 và 6.063.

## Ngày 3 · Tạo measure và bảng tổng kết

| Bảng tổng kết | Hàng hoặc bộ lọc | Chỉ số |
| --- | --- | --- |
| Giá theo khu vực | Nguồn và quận/huyện trên train | Số tin, diện tích trung vị, giá tháng trung vị, trung vị giá/m². |
| Điểm test theo mô hình | Trung vị khu vực, Ridge, Random Forest | Số tin, số nhóm, MAE, RMSE, R², phần dư trung bình và tỷ lệ giảm MAE so với trung vị khu vực. |
| Sai số theo nhóm | Nguồn, khu vực hoặc nhóm giá trên test | Số tin, số nhóm, MAE, phần dư trung bình và cờ nhóm dưới 30 tin. |

1. Đếm tin test bằng khóa tin duy nhất và đếm nhóm bằng khóa nhóm duy nhất. Khi chọn cả ba mô hình, báo cáo có 2.021 tin test dù bảng dự đoán chứa 6.063 dòng. Tính giá/m² cho từng tin train trước khi lấy trung vị theo bộ lọc. [Microsoft Learn · DISTINCTCOUNT](https://learn.microsoft.com/en-us/dax/distinctcount-function-dax) · [MEDIANX](https://learn.microsoft.com/en-us/dax/medianx-function-dax)
2. Tính MAE bằng trung bình của `ABS(residual_vnd)` và RMSE bằng căn bậc hai của trung bình bình phương phần dư. Với R², lấy 1 trừ tỷ số giữa tổng bình phương phần dư và tổng bình phương độ lệch của giá rao so với giá rao trung bình trong cùng phạm vi. Dùng ô trống cho nhóm thiếu dữ liệu hoặc khi mẫu số của R² bằng 0. Tỷ lệ giảm MAE bằng `(MAE_mốc − MAE_mô_hình) / MAE_mốc` trên cùng bộ lọc nguồn, khu vực và nhóm giá. Chỉ tính chỉ số sai số cho một mô hình trong mỗi ô hoặc thẻ. [Microsoft Learn · HASONEVALUE](https://learn.microsoft.com/en-us/dax/hasonevalue-function-dax)
3. Đối chiếu các giá trị dưới đây trước khi làm tròn. Giữ giá và sai số theo VND/tháng trong phép tính. Dùng đơn vị nghìn hoặc triệu đồng trên hình nếu ghi nhãn tương ứng.

```dax
Số tin test = DISTINCTCOUNT(FactTest[listing_key])

Trung vị giá mỗi m² =
MEDIANX(FactTrain, DIVIDE(FactTrain[price_vnd], FactTrain[area_m2]))

MAE test =
IF(
    HASONEVALUE(DimModel[model]),
    AVERAGEX(FactTest, ABS(FactTest[residual_vnd]))
)
```

| Ca đối chiếu | Giá trị từ Python |
| --- | ---: |
| Train Kaggle và Phongtro123 | 4.120 và 3.978 tin |
| Giá rao trung vị train Kaggle và Phongtro123 | 3.000.000 và 3.900.000 đồng/tháng |
| Test của từng mô hình | 2.021 tin, 1.944 nhóm |
| MAE test của trung vị khu vực, Ridge, Random Forest | 917.625, 724.261, 681.234 đồng/tháng |
| Random Forest trên test Kaggle | 1.020 tin, MAE 747.289 đồng/tháng |
| Random Forest ở nhóm test dưới 2,5 triệu | 407 tin, MAE 860.047 đồng/tháng |

**Đầu ra đạt yêu cầu** · Ba bảng hiển thị đúng đơn vị và các ca đối chiếu khớp bảng Python sau cùng quy tắc làm tròn. Dòng tổng MAE trong một mô hình tính trực tiếp trên các tin đang lọc. Tổng số tin và nhóm dùng giá trị duy nhất trong phạm vi lọc. [Thống kê EDA](../../reports/eda_tong_quan.csv) · [Điểm test](../../reports/ket_qua_test.csv) · [Sai số theo nhóm](../../reports/sai_so_theo_nhom.csv)

## Ngày 4 · Dựng ba trang báo cáo và thử bộ lọc

1. **Giá theo khu vực.** Dùng ma trận nguồn và khu vực, kèm giá trung vị, giá/m² và số tin train. Thêm biểu đồ cột giá trung vị và bộ lọc nguồn, khu vực. Ghi khoảng thời gian đăng quan sát được của hai nguồn để đặt các mức giá đúng bối cảnh.
2. **So sánh mô hình.** Dùng bảng điểm test, biểu đồ MAE theo phương pháp và thẻ số tin, số nhóm. Cho thấy cả ba phương pháp trên cùng phạm vi. Dùng nhãn “mô hình chọn bằng CV” cho Random Forest. Ghi rõ đây là giá thuê rao theo tháng và các điểm trên trang đo ở tập test.
3. **Sai số theo nhóm.** Dùng bảng và biểu đồ theo nguồn, khu vực hoặc nhóm giá. Chọn Random Forest làm bộ lọc mặc định của trang này. Hiển thị cỡ mẫu và định dạng cảnh báo cho nhóm dưới 30 tin. Ghi phần dư dương ứng với dự đoán thấp hơn giá rao. Thử chọn Kaggle, một khu vực và từng nhóm giá. Dùng thao tác xóa bộ lọc để đối chiếu số liệu toàn tập.

**Đầu ra đạt yêu cầu** · Ba trang có tên, cỡ mẫu, đơn vị và bộ lọc phù hợp. Lọc mô hình trên trang sai số cập nhật đúng mô hình. Trang so sánh có thể hiển thị đủ ba phương pháp trên cùng lựa chọn nguồn và khu vực.

## Ngày 5 · Làm mới và bàn giao

1. Tạo lại hai CSV bằng script. Mở bản sao `.pbix`, đổi `pDataFolder` trỏ tới thư mục CSV hợp lệ khác rồi làm mới. Kiểm số dòng, nhãn Tiếng Việt, kiểu số, sáu ca đối chiếu và bộ lọc. Ghi kết quả trong `reports/huong_dan_powerbi.md` cùng phiên bản dữ liệu và đường dẫn tương đối.
2. Ghi lệnh tạo CSV, cách mở `.pbix`, cách đặt tham số và ý nghĩa từng trang. Bàn giao `.pbix`, script, hướng dẫn và các CSV cần thiết trong cùng mốc dữ liệu. Nếu dùng bảng hoặc hình Power BI trong báo cáo DS111, ghi rõ train hay test và so lại chỉ số trước khi xuất.
3. Khi tạo bản chia sẻ ngoài nhóm, dùng bảng tổng hợp hoặc ảnh đã rà thay cho dữ liệu cấp tin. Kế hoạch làm việc dùng Power BI Desktop với dữ liệu cục bộ, phù hợp cho việc hoàn thiện và trình bày đồ án.

**Đầu ra đạt yêu cầu** · `reports/DS111_TongKet.pbix` mở được và làm mới thành công từ tham số thư mục. `reports/huong_dan_powerbi.md` ghi lệnh chạy, cấu hình kết nối và kết quả sáu ca đối chiếu để người khác lặp lại.

## Nghiệm thu

- [x] Tạo lại được hai CSV và làm mới Power BI bằng tham số thư mục. Bản sao kết nối được với thư mục CSV thứ hai.
- [x] Đã đối chiếu bảng, biểu đồ, số liệu và đơn vị trên cả ba trang trong Power BI Desktop.
- [x] Sáu ca đối chiếu khớp Python. Số tin và nhóm test dùng khóa duy nhất trong phạm vi lọc.
- [x] Đã mở lại tệp `.pbix` bàn giao và làm mới trên Power BI Desktop. Gói bàn giao có dự án nguồn, CSV, script xuất CSV và hướng dẫn.
