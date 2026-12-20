# Kế hoạch 8 tuần đồ án DS111

**Đề tài** · Phân tích và dự đoán giá thuê phòng trọ tại TP.HCM từ dữ liệu tin đăng trực tuyến.

Phạm vi gồm phòng trọ và phòng cho thuê tại TP.HCM. Biến mục tiêu là **giá thuê rao theo tháng**, tính bằng VND. Hai nguồn đã chốt là Kaggle và Phongtro123. Mục tiêu trong đề cương là 3.000–10.000 tin sau làm sạch với ít nhất 8 thuộc tính mỗi tin. [Đề cương DS111](de-an-ds111.pdf) · [Tổng kết tuần 1](../reports/tong_ket_tuan_01.md)

Kế hoạch dùng ngày 1–5 tính từ đầu mỗi tuần để nhóm tự gắn với lịch học. Mọi đường dẫn trong bảng tính từ gốc dự án. Các tệp đầu ra được tạo vào tuần tương ứng. Nhóm có thể điền người phụ trách và người rà soát ngay trên kế hoạch trước khi bắt đầu. [Hướng dẫn cài đặt và chạy script](../README.md)

| Tuần | Quy trình | Đầu ra chuyển giao chính |
| --- | --- | --- |
| 1 | [Thu thập dữ liệu thô](ke-hoach/tuan-01-thu-thap-du-lieu.md) | JSON nguồn, CSV đã gộp và báo cáo kiểm tra mẫu |
| 2 | [Làm sạch và chuẩn hóa](ke-hoach/tuan-02-lam-sach-chuan-hoa.md) | Bộ dữ liệu sạch, từ điển dữ liệu và danh sách chia tập |
| 3 | [Phân tích khám phá và trực quan hóa](ke-hoach/tuan-03-phan-tich-kham-pha.md) | Notebook EDA, bảng thống kê và biểu đồ |
| 4 | [Kỹ thuật đặc trưng](ke-hoach/tuan-04-ky-thuat-dac-trung.md) | Mã tạo đặc trưng, dữ liệu huấn luyện và danh sách cột được phép dùng |
| 5 | [Xây dựng và so sánh mô hình](ke-hoach/tuan-05-xay-dung-va-so-sanh-mo-hinh.md) | Kết quả kiểm định chéo, mô hình đã lưu và biên bản chọn mô hình |
| 6 | [Giải thích mô hình](ke-hoach/tuan-06-giai-thich-mo-hinh.md) | Bảng độ quan trọng, biểu đồ và nhận xét dựa trên dữ liệu kiểm định |
| 7 | [Đánh giá, kết luận và hạn chế](ke-hoach/tuan-07-danh-gia-va-ket-luan.md) | Chỉ số trên tập kiểm tra và phân tích sai số |
| 8 | [Báo cáo và thuyết trình](ke-hoach/tuan-08-bao-cao-va-thuyet-trinh.md) | Báo cáo PDF, slide và hướng dẫn tái lập |

## Tuần 1 · Thu thập dữ liệu thô

**Mục tiêu** · Tạo một đợt dữ liệu có thể truy về từng tin, thời điểm lấy và bộ lọc đã dùng.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Chốt phạm vi và nguồn | Đề cương, `README.md`, `requirements.txt`, `scripts/crawl_chotot.py` | Tạo môi trường Python. Ghi danh mục phòng trọ, khu vực dự kiến phủ, khoảng thời gian lấy tin và các trường tối thiểu gồm mã tin, giá, diện tích, khu vực, loại tin hoặc dấu hiệu xác định loại tin. Kiểm tra điều kiện sử dụng của nguồn. Xác nhận cấu hình danh mục, mã khu vực và tên tham số bằng dữ liệu mẫu. | `reports/thu_thap.md` ghi nguồn, phạm vi, cấu hình và người phụ trách. |
| Ngày 2 · Chạy thử | Cấu hình đã kiểm tra và ít nhất một khu vực có mã | Từ thư mục gốc, chạy `scripts/crawl_chotot.py crawl --test --no-bands` bằng Python trong `.venv`, rồi chạy lệnh `merge` theo README. Đối chiếu các tin đầu tiên về mã, giá, đơn vị, diện tích, khu vực và loại tin. Kiểm tra cả tiêu đề và mô tả trước khi chia sẻ dữ liệu vì văn bản có thể chứa thông tin liên hệ. | JSON mẫu trong `data/raw/chotot/`, `data/interim/chotot_merged.csv`, `data/interim/chotot_bad_rows.csv` và ghi chú cấu hình đã xác nhận. |
| Ngày 3–4 · Thu thập theo phạm vi đã chốt | Mẫu đạt yêu cầu, danh sách khu vực, cấu hình thu thập | Ghi số trang, số tin, thời điểm, lỗi và khu vực còn thiếu. Script dùng JSON trong `data/raw/chotot/` làm checkpoint. Nếu đổi bộ lọc hoặc bắt đầu đợt mới, chạy `merge` cho đợt cũ rồi chuyển JSON và lưu bản CSV theo `batch_id` trước khi chạy tiếp. Tuần 2 nhận CSV của mọi đợt được chọn. Nếu nguồn dừng truy cập, ghi phần đã thu được và cân nhắc dữ liệu được phép sử dụng. Với nguồn hai, kiểm tra phạm vi và nguồn gốc trước khi gộp. | JSON và CSV gộp cuối mỗi đợt, `reports/nhat_ky_thu_thap.csv` với `source`, `batch_id`, `collected_at`, `area_filter`, `pages`, `rows`, `status`. Với hai nguồn, thêm `data/interim/phongtro123_raw.csv`. |
| Ngày 5 · Kiểm tra và bàn giao | JSON, CSV gộp, nhật ký | Lấy ngẫu nhiên 30–50 tin với seed ghi lại, hoặc kiểm tra toàn bộ nếu có ít hơn. Phân mẫu theo nguồn và khu vực nếu có thể. Ghi giá, diện tích, khu vực có khớp hay không và đánh dấu riêng tin gốc đã biến mất. Thống kê số tin theo nguồn, khu vực, tỷ lệ thiếu và số dòng trước/sau gộp theo `list_id`. | `data/interim/kiem_tra_mau.csv` và bản cập nhật `reports/thu_thap.md` có số mẫu kiểm được, lỗi phát hiện và vùng còn thiếu. |

**Nghiệm thu** · Có dữ liệu đọc được bằng pandas, truy vết được nguồn và đợt thu thập, và đã xác nhận giá là giá thuê theo tháng. Nếu phát hiện lỗi đơn vị hoặc lọc sai loại tin, sửa cấu hình và kiểm lại mẫu trước khi chốt dữ liệu.

## Tuần 2 · Làm sạch và chuẩn hóa

**Mục tiêu** · Tạo bộ dữ liệu có thể giải thích từng quyết định giữ, sửa, loại và ghép tin. Chốt tập kiểm tra cuối tuần để các tuần sau dùng nhất quán.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Ánh xạ cột và đơn vị | CSV tuần 1, mẫu đã đối chiếu | Xác nhận tên và kiểu cột theo từng nguồn. Tạo `record_id` bằng cặp nguồn và mã tin để nhận ra cùng một tin qua nhiều đợt. Chuẩn hóa giá về `price_vnd`, diện tích về `area_m2`, vị trí về `district` và `ward` khi có, thời gian đăng về một định dạng nhất quán. Giữ giá trị gốc trong dữ liệu trung gian để đối chiếu. | `reports/tu_dien_du_lieu.csv` với `column`, `source_field`, `type`, `unit`, `nullable`, `rule`, `example`. |
| Ngày 2 · Lọc và rà dữ liệu | Ánh xạ cột và CSV nguồn | Đánh dấu tin sai phạm vi, thiếu giá hoặc diện tích, giá thương lượng, giá/diện tích không dương và mã tin không hợp lệ. Đưa giá ngoài 500.000–15.000.000 VND/tháng hoặc diện tích ngoài 8–80 m² vào danh sách rà thủ công. Chốt giữ hay loại theo bằng chứng từ tin và ghi một lý do chính cho mỗi dòng bị loại để đối soát số lượng. | `notebooks/02_lam_sach.ipynb`, `data/interim/tin_can_ra_soat.csv`, `reports/thong_ke_lam_sach.csv`. |
| Ngày 3–4 · Lọc trùng | Các dòng hợp lệ và bảng ánh xạ | Loại trùng theo mã trong từng nguồn, rồi kiểm tra tin đăng lại theo địa chỉ, diện tích, giá và văn bản. Với hai nguồn, kiểm tra ánh xạ `SOURCES` và xử lý trường hợp không có cặp ứng viên trước khi dùng `scripts/dedup_cross_source.py`. Lấy tối đa 100 cặp ghép để chấm đúng/sai và, nếu đủ lực, lấy thêm tối đa 100 tin để tìm bản trùng bị bỏ sót. Ghi số cặp được kiểm và precision. Với mẫu tìm trùng thủ công, ước lượng recall bằng tỷ lệ bản trùng đã xác minh mà thuật toán thực sự ghép. Rà các cụm lớn để phát hiện nhiều phòng khác nhau bị gộp. | `data/processed/dedup_pairs_labeled.csv` nếu có cặp được gán nhãn, `reports/loc_trung.md` ghi ngưỡng và kết quả kiểm, `data/processed/rentals_clean.csv` với một dòng đại diện mỗi phòng đã nhận diện. |
| Ngày 5 · Chốt tập huấn luyện và tập kiểm tra | `rentals_clean.csv`, thông tin cụm và vị trí đã xác minh | Chia khoảng 80% huấn luyện và 20% kiểm tra bằng seed `42`. Nếu còn nhiều dòng liên quan cùng phòng hoặc cùng cơ sở cho thuê đã xác minh, chia theo nhóm để các dòng liên quan nằm cùng tập. Ghi quy tắc nhóm, số dòng, số nhóm và phiên bản dữ liệu. Các tuần 3–6 chỉ dùng tập huấn luyện để EDA, chọn đặc trưng, chọn mô hình và giải thích. | `data/processed/split.csv` với `record_id`, `split` (`train`/`test`), `group_id` nếu có. `reports/phien_ban_du_lieu.md` ghi nguồn, số dòng, seed và cách chia. |

**Nghiệm thu** · `record_id` duy nhất, giá và diện tích hợp lệ, mỗi dòng sạch xuất hiện đúng một lần trong `split.csv`, không có nhóm giao nhau giữa hai tập. Bảng làm sạch đối soát được số dòng đầu vào, bị loại, gộp trùng và giữ lại. Nếu dùng riêng Chợ Tốt, vẫn ghi cách kiểm tra tin đăng lại trong cùng nguồn.

## Tuần 3 · Phân tích khám phá và trực quan hóa

**Mục tiêu** · Trả lời các câu hỏi về giá theo khu vực và diện tích bằng bảng, biểu đồ và nhận xét có quy mô mẫu.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Kiểm tra mẫu phân tích | `rentals_clean.csv`, `split.csv`, từ điển dữ liệu | Lấy các dòng `train` theo `record_id`. Tính số tin, tỷ lệ thiếu, trung vị, phân vị 25% và 75% của giá và diện tích. Tính `price_per_m2 = price_vnd / area_m2` để mô tả dữ liệu. | `notebooks/03_eda.ipynb`, `reports/eda_tong_quan.csv`. |
| Ngày 2–3 · So sánh giá và khu vực | Mẫu phân tích | Vẽ histogram giá, biểu đồ giá trung vị theo khu vực, scatter diện tích–giá và biểu đồ giá/m² theo nhóm diện tích. Ghi đơn vị, số tin và nhóm ít mẫu. Tóm tắt ít nhất ba quan sát có số liệu. | `reports/eda_theo_khu_vuc.csv` với khu vực, số tin, giá trung vị và trung vị giá/m². Biểu đồ trong `reports/figures/` gồm `gia_phan_bo.png`, `gia_theo_khu_vuc.png`, `gia_theo_dien_tich.png` và `gia_m2_theo_nhom_dien_tich.png`. |
| Ngày 4–5 · Kiểm tra giả thuyết và chốt nhận xét | Bảng khu vực và biểu đồ | Tính Spearman cho diện tích và giá, cùng diện tích và giá/m² nếu phù hợp. Ghi cỡ mẫu, hệ số và cách xử lý thiếu. Khi đủ mẫu, có thể kiểm định khác biệt giữa các khu vực. Ghi nhận rằng giá/m² có diện tích ở mẫu số khi diễn giải mối liên hệ với diện tích. Đề xuất các đặc trưng khả thi cho tuần 4 dựa trên độ phủ dữ liệu. | `reports/nhan_xet_eda.md` liên kết đến biểu đồ, nêu quan sát, số liệu và hạn chế. |

**Nghiệm thu** · Notebook chạy lại được từ dữ liệu tuần 2. Mỗi biểu đồ có nhãn, đơn vị và nhận xét. Các nhóm ít mẫu được đánh dấu khi so sánh. Giá/m² chỉ xuất hiện trong phân tích mô tả và các bảng đánh giá phù hợp.

## Tuần 4 · Kỹ thuật đặc trưng

**Mục tiêu** · Tạo bộ đặc trưng dùng được tại thời điểm dự đoán, với cùng quy tắc cho dữ liệu huấn luyện và dữ liệu mới.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Chốt danh sách cột | Từ điển dữ liệu, báo cáo EDA | Chốt `price_vnd` làm mục tiêu mặc định. Chọn đặc trưng sẵn có như `area_m2`, `district`, `ward` khi đủ tỷ lệ có dữ liệu, tình trạng nội thất và tiện nghi. Loại giá, giá/m², `price_band`, tỷ lệ cọc tính bằng giá thuê, mã tin và nhãn chia tập khỏi biến đầu vào. Dùng tiêu đề và mô tả để trích tiện nghi, rồi bỏ văn bản thô khỏi tập đầu vào. | `reports/danh_sach_dac_trung.csv` với `feature`, `source`, `type`, `missing_rule`, `used_in_model`, `reason`. |
| Ngày 2–3 · Trích và kiểm tra tiện nghi | Cột cấu trúc, tiêu đề và mô tả của tập train | Tạo đặc trưng máy lạnh, gác lửng, WC riêng, chỗ để xe hoặc nội thất theo mức độ có dữ liệu. Kiểm thủ công mẫu có nhắc, phủ định và bỏ trống, chẳng hạn “máy lạnh”, “không có máy lạnh” và mô tả rỗng. Ghi quy tắc phân biệt có, xác nhận không có và chưa rõ. Ghi độ phủ của từng đặc trưng theo nguồn. | `scripts/build_features.py`, `notebooks/04_dac_trung.ipynb`, `reports/kiem_tra_dac_trung.csv` tổng hợp kết quả kiểm mẫu. |
| Ngày 4–5 · Chuẩn bị tiền xử lý | Mã tạo đặc trưng và `split.csv` | Xuất bảng đặc trưng train với `record_id` để nối nhãn. Lập cấu hình điền thiếu, chuẩn hóa biến số khi cần và one-hot cho biến phân loại có xử lý khu vực mới. Đặt các phép học thống kê vào `Pipeline` của mô hình để chỉ khớp trên phần huấn luyện của từng fold ở tuần 5. Chuẩn bị phiên bản thư viện cho notebook và mô hình. | `data/processed/features_train.csv`, danh sách thư viện cập nhật trong `requirements.txt`, quy tắc tiền xử lý trong notebook hoặc mã dùng lại. |

**Nghiệm thu** · Mỗi dòng đặc trưng khớp đúng một dòng train, các ca thiếu/phủ định đã được kiểm, danh sách cột khớp giữa mã và tài liệu. Mã tạo đặc trưng chạy được khi đầu vào thiếu giá thuê và khi có khu vực chưa xuất hiện lúc huấn luyện.

## Tuần 5 · Xây dựng và so sánh mô hình

**Mục tiêu** · Chọn mô hình bằng kết quả kiểm định chéo trên tập train và lưu cấu hình trước khi sử dụng tập test.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Tạo fold và mô hình cơ sở | `features_train.csv`, `rentals_clean.csv`, `split.csv` | Nối `price_vnd` theo `record_id`. Dùng 5 fold nếu quy mô cho phép, cùng cách nhóm như lần chia train/test nếu có nhóm. Lưu danh sách fold để tái lập. Ở mỗi fold, dự đoán bằng trung vị giá theo khu vực tính trên phần huấn luyện của fold. Với khu vực chưa gặp, dùng trung vị toàn phần huấn luyện của fold. | `data/processed/train_folds.csv` với `record_id`, `fold` và kết quả mô hình cơ sở trên từng fold. |
| Ngày 2–3 · Huấn luyện và so sánh | Các fold cố định và cấu hình tiền xử lý | Chạy Ridge và Random Forest trên cùng fold với cùng dữ liệu đầu vào. Tìm siêu tham số trong phạm vi nhỏ đã ghi trước. Khớp tiền xử lý lại trong từng fold. Dùng MAE theo VND/tháng làm chỉ số chọn mô hình. Ghi MAE trung bình và độ lệch chuẩn giữa các fold, thêm RMSE và R² nếu phù hợp. Nếu thử huấn luyện trên `log1p(price_vnd)`, chuyển dự đoán về VND bằng `expm1` trước khi so MAE. | `notebooks/05_mo_hinh.ipynb`, `reports/ket_qua_cv.csv` với `model`, `params`, `fold`, `n_validation`, `mae_vnd`, `rmse_vnd`, `r2`. |
| Ngày 4–5 · Chốt cấu hình và lưu mô hình | Kết quả kiểm định chéo | Chọn theo MAE trung bình và ghi mức dao động. Khi kết quả gần nhau, ghi lý do chọn mô hình dựa trên độ ổn định và độ phức tạp. Huấn luyện lại các mô hình so sánh đã chốt trên toàn bộ tập train. Lưu pipeline, bảng trung vị của mô hình cơ sở và quy tắc chỉ số. Thử nạp lại và dự đoán trên vài dòng train. | `data/processed/models/` chứa pipeline và bảng trung vị, `reports/lua_chon_mo_hinh.md` ghi mô hình chọn, tham số, phiên bản dữ liệu và thư viện. |

**Nghiệm thu** · Cả ba phương pháp dùng cùng fold và cùng cách tính chỉ số. Mô hình đã lưu nạp lại được. Báo cáo ghi rõ mô hình được chọn và số liệu CV làm căn cứ. Tập test được giữ riêng đến tuần 7.

## Tuần 6 · Giải thích mô hình

**Mục tiêu** · Mô tả mô hình dựa vào những biến nào và các dự đoán ví dụ thay đổi ra sao.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Chọn cách giải thích | Mô hình và cấu hình tuần 5, `train_folds.csv`, danh sách đặc trưng | Tái tạo mô hình với cấu hình đã chốt trên phần huấn luyện của một hoặc nhiều fold. Giữ phần validation tương ứng để đo độ quan trọng. Chốt MAE làm thước đo và ghi số mẫu được dùng. | `notebooks/06_giai_thich.ipynb` ghi fold, tập dữ liệu, cấu hình và phương pháp. |
| Ngày 2–3 · Độ quan trọng chung | Pipeline và validation của các fold đã chọn | Dùng permutation importance ở mức cột đầu vào trước one-hot. Lặp lại phép hoán vị và ghi mức MAE tăng trung bình, độ dao động và đơn vị. Nếu làm SHAP, ghi rõ thang dự đoán mà giá trị giải thích đang dùng. Rà nhóm biến tương quan khi diễn giải thứ hạng. | `reports/do_quan_trong_dac_trung.csv`, `reports/figures/do_quan_trong_dac_trung.png`. |
| Ngày 4–5 · Ví dụ cụ thể | Mô hình của fold và một vài dòng validation | Chọn 2–3 phòng ví dụ có khu vực hoặc diện tích khác nhau. Ghi đặc trưng chính, giá dự đoán và quan sát. Có thể đổi một đặc trưng trong một kịch bản hợp lý để minh họa mức dự đoán thay đổi. Diễn giải kết quả như mô tả hành vi mô hình trên dữ liệu tin đăng. | `reports/giai_thich_mo_hinh.md` kèm ví dụ đã bỏ thông tin nhận dạng và liên kết đến bảng kết quả. |

**Nghiệm thu** · Có ít nhất một biểu đồ và hai ví dụ giải thích được. Mỗi nhận xét dẫn được về bảng, fold hoặc ví dụ cụ thể. Báo cáo giới hạn kết luận ở mối liên hệ trong dữ liệu và phản ứng của mô hình.

## Tuần 7 · Đánh giá, kết luận và hạn chế

**Mục tiêu** · Đo sai số cuối trên cùng tập test giữ riêng, xác định nhóm sai nhiều và trả lời câu hỏi nghiên cứu.

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1 · Chạy đánh giá đã chốt | `split.csv`, `rentals_clean.csv`, mã tạo đặc trưng, mô hình đã lưu | Lấy đúng các dòng `test`. Áp dụng quy tắc tạo đặc trưng và pipeline đã khớp trên train. Kiểm tra số dự đoán và `record_id` khớp một-một với giá thật. Chạy cùng tập test cho mô hình cơ sở, Ridge và Random Forest đã chốt. | `notebooks/07_danh_gia.ipynb`, `data/processed/test_predictions.csv` với `record_id`, `model`, `actual_vnd`, `predicted_vnd`, `residual_vnd`. |
| Ngày 2–3 · Đo sai số và phân tích nhóm | `test_predictions.csv` và thuộc tính nhóm | Tính MAE, RMSE và R² cho từng mô hình. Dùng `residual_vnd = actual_vnd - predicted_vnd`, nên số dương thể hiện dự đoán thấp. Tính MAE theo khu vực và nhóm giá, kèm số tin mỗi nhóm. Dùng ranh giới nhóm giá chốt từ train hoặc ngưỡng nghiệp vụ ghi trước. Vẽ giá thực so với giá dự đoán và phần dư. | `reports/ket_qua_test.csv`, `reports/sai_so_theo_nhom.csv`, `reports/figures/thuc_te_vs_du_doan.png` và `reports/figures/phan_du.png`. |
| Ngày 4–5 · Rà lỗi và viết kết luận | Bảng test, EDA và kết quả giải thích | Rà thủ công các trường hợp sai nhiều để phân biệt lỗi dữ liệu, nhóm ít mẫu và thiếu thông tin tiện nghi. Mức chênh lớn là tín hiệu để kiểm tra tin, nên chỉ nêu nhận định có đối chiếu. Giữ mô hình đã chọn bằng CV và ghi kết quả test kể cả khi mô hình cơ sở tốt hơn. Nêu hạn chế về giá rao, thời điểm lấy tin, độ phủ địa lý và nguồn. | `reports/ket_luan_va_han_che.md` trả lời từng câu hỏi nghiên cứu bằng số liệu và chỉ đến bảng hoặc hình tương ứng. |

**Nghiệm thu** · Mọi mô hình được chấm trên cùng `record_id` và cùng đơn vị. Bảng tổng hợp khớp với dự đoán chi tiết. Các ngưỡng, đặc trưng và tham số đã chốt được giữ trong lần đánh giá cuối. Nhóm có ít mẫu được ghi rõ trong phân tích sai số.

## Tuần 8 · Báo cáo và thuyết trình

**Mục tiêu** · Hoàn thành bản nháp báo cáo, slide và hướng dẫn tái lập theo tài liệu mẫu. Tuần 10 bổ sung bằng chứng, diễn tập và chốt gói nộp. [Kế hoạch chi tiết tuần 8](ke-hoach/tuan-08-bao-cao-va-thuyet-trinh.md)

| Giai đoạn | Đầu vào | Việc thực hiện | Đầu ra |
| --- | --- | --- | --- |
| Ngày 1–2 · Viết báo cáo | Mẫu DS111, nhật ký thu thập và kết quả EDA, CV, test | Soạn 5–10 trang nội dung. Giới thiệu gồm hai đoạn và có cam kết minh bạch. Mô tả bộ dữ liệu trước khi trình bày phương pháp, EDA, kết quả và kết luận. Thêm tài liệu tham khảo và phụ lục phân công. | Bản nháp `reports/bao_cao_ds111.docx` và `reports/bao_cao_ds111.pdf`. |
| Ngày 3 · Làm slide | Bản báo cáo đã rà, các biểu đồ chính | Trình bày mặt bằng giá trước, sau đó giải thích mô hình ước lượng giá và sai số của mô hình. Dùng biểu đồ dễ đọc và giữ cỡ mẫu, đơn vị và điều kiện so sánh ngay trên slide. Chuẩn bị phần giải thích lọc trùng, chia tập và MAE. Có thể thêm dashboard nếu phần báo cáo và kiểm tra tái lập đã hoàn tất. | `reports/thuyet_trinh_ds111.pdf`, tệp nguồn slide nếu nhóm dùng PowerPoint hoặc công cụ tương đương. |
| Ngày 4 · Chạy lại và rà gói nộp | Repository, README, phiên bản dữ liệu đã chốt, báo cáo và slide | Nhờ một thành viên chạy theo README từ môi trường mới với dữ liệu mà nhóm có quyền dùng. Đối chiếu số dòng sau làm sạch, bảng CV và bảng test với báo cáo. Dùng bảng tổng hợp hoặc mẫu đã khử thông tin nhận dạng trong gói chia sẻ. Rà tên tệp, liên kết và phiên bản thư viện. | `reports/kiem_tra_tai_lap.md` ghi môi trường, phiên bản dữ liệu, các bước chạy và số liệu đối soát. README có chỉ dẫn chạy theo thứ tự. |
| Ngày 5 · Diễn tập và bàn giao bản nháp | Báo cáo, slide và kết quả kiểm tra tái lập | Chia người nói, bấm giờ và ghi phần cần sửa, nguồn cần bổ sung và tình trạng demo để tuần 10 xử lý. | Word/PDF, PowerPoint/PDF và danh sách hạng mục tuần 10. |

**Nghiệm thu bản nháp** · Người rà soát tìm được đường dẫn từ mỗi chỉ số chính về bảng và notebook đã tạo ra nó. Số tin, MAE và mô hình được chọn thống nhất giữa báo cáo, slide và mã.

## Mở rộng tuần 9 · Kết nối Power BI

Dùng đầu ra DS111 đã chốt để dựng các bảng tương tác về giá theo khu vực, điểm test và sai số theo nhóm. Kế hoạch ghi dữ liệu đầu vào, các measure, bộ lọc, bước làm mới và số liệu cần đối chiếu. [Kế hoạch tuần 9](ke-hoach/tuan-09-tong-ket-power-bi.md)

## Mở rộng tuần 10 · Hoàn thiện báo cáo, slide và demo

Đối chiếu quy định của lớp, hoàn thiện bằng chứng cho năm câu hỏi đề cương, nghiệm thu Word/PDF và PowerPoint, diễn tập demo và kiểm tra gói nộp. [Kế hoạch chi tiết tuần 10](ke-hoach/tuan-10-hoan-thien-bao-cao-slide-demo.md)

## Mở rộng tuần 11 · Workbook ghi lại quy trình

Đối chiếu yêu cầu trong ảnh, tập hợp nguồn, từ điển và tần số dữ liệu, rồi ghi từng bước từ thu thập đến bàn giao vào một workbook. [Kế hoạch tuần 11 · Workbook và đối chiếu yêu cầu](ke-hoach/tuan-11-workbook-do-an-ds111.md)
