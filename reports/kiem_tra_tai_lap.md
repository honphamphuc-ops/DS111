# Tuần 8 · Ngày 3–4 · Slide và kiểm tra tái lập DS111

Nội dung đối chiếu bên dưới thuộc bản tuần 8. [Slide PowerPoint hiện tại](tuan_10/Nhom31_Slides.pptx) · [Slide PDF hiện tại](tuan_10/Nhom31_Slides.pdf) · [Báo cáo Word hiện tại](tuan_10/Nhom31_Bao_cao_PowerBI.docx) · [Truy vết ngày 1–2](truy_vet_so_lieu_va_soan_bao_cao.md)

## Ngày 3 · Slide và lời trình bày

Bài trình bày có **12 slide chính** và **1 slide hỏi đáp**, khung 16:9. Mỗi slide có ghi chú lời nói, mốc thời gian, câu chuyển hoặc nguồn số liệu phù hợp. Mục tiêu thời lượng của 12 slide chính là **9 phút 45 giây**. Phần hỏi đáp và demo chạy sau phần này. Bản PDF được xuất bằng PowerPoint. Đã mở lại cả 13 trang PDF, đối chiếu chữ, số, bố cục và vùng hiển thị. [Kế hoạch tuần 8](../docs/ke-hoach/bao-cao-va-thuyet-trinh.md)

| Slide | Nội dung và đối chiếu |
| --- | --- |
| 1–3 | Bìa, lộ trình và bài toán hồi quy giá thuê rao. Slide 3 ghi nguồn và phạm vi AI hỗ trợ đúng với đoạn minh bạch của báo cáo. |
| 4–6 | Hai giai đoạn đăng tin, số tin theo bước xử lý, chia theo nhóm và MAE trên 5 fold validation. [Hồ sơ dữ liệu](phien_ban_du_lieu.md) · [Tổng hợp CV](tong_hop_cv.csv) |
| 7–8 | Ví dụ Quận 1 và Phú Nhuận, xu hướng giá/m² theo diện tích, số tin theo nguồn và giới hạn của từ khóa tiện nghi. [Giá theo khu vực](eda_theo_khu_vuc.csv) · [Nhóm diện tích](eda_theo_nhom_dien_tich.csv) · [Tiện nghi](eda_tien_nghi.csv) |
| 9–10 | Bảng ba phương pháp trên cùng tập test, giải thích độ quan trọng trên validation và sai số hai đầu dải giá trên test. [Điểm test](ket_qua_test.csv) · [Hoán vị](do_quan_trong_dac_trung.csv) · [Sai số theo nhóm](sai_so_theo_nhom.csv) |
| 11–13 | Hai ca ẩn danh, kết luận, điểm chuyển sang Power BI và hỏi đáp. [Bảng rà sai số](ra_soat_sai_so_test.csv) · [Hướng dẫn Power BI](huong_dan_powerbi.md) |

**Đọc thử** · Giọng tiếng Việt Microsoft An có sẵn trên Windows đọc 12 ghi chú theo thứ tự từ đầu đến cuối ở tốc độ 0,65×. Phần lời mất **8 phút 53 giây**. Tính thêm 2 giây cho mỗi lần chuyển trong 11 lần chuyển slide thì hết khoảng **9 phút 15 giây**. Lần kiểm này dùng giọng đọc máy. Nhóm sẽ đo thời lượng của từng người khi diễn tập ngày 5.

**Điểm chuyển demo** · Mở sẵn `DS111_TongKet.pbix`. Sau slide 12, chuyển sang **Giá theo khu vực** để lọc nguồn và khu vực, rồi mở **So sánh mô hình** và **Sai số theo nhóm**. Các slide 9–11 có số liệu đã kiểm để trình bày dự phòng. [Báo cáo Power BI](DS111_TongKet.pbix)

## Ngày 4 · Phạm vi và điều kiện tái lập

Lần kiểm bắt đầu từ dữ liệu sạch **DS111-W02-v1**, danh sách chia train/test, kết quả CV và ba mô hình đã khớp trên train. Đã tạo thư mục mới dưới `.venv/week08-slides/`, sao chép **487 tệp**, gồm **473 checkpoint Phongtro123**, CSV nguồn Kaggle và các đầu vào đánh giá theo đúng đường dẫn tương đối. Các đầu ra của lần kiểm được tạo từ thư mục trống. Đã chạy cả **8 ô mã** của notebook đánh giá theo thứ tự. [Notebook đánh giá](../notebooks/danh_gia_mo_hinh.ipynb) · [Hồ sơ phiên bản](phien_ban_du_lieu.md)

- Môi trường đã dùng là Windows, Python 3.14.5, pandas 3.1.2, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.9.1, joblib 1.6.0, Matplotlib 3.11.2 và Unidecode 1.4.0. `pip check` trả về không có lỗi phụ thuộc. [Danh sách thư viện](../requirements.txt) · [Cấu hình mô hình](../data/processed/models/model_config.json)
- Notebook kiểm SHA-256 của **6 đầu vào có ghi trong cấu hình và 3 tệp mô hình** trước khi nạp. Có **8.098 tin train**, **2.021 tin test**, **1.944 nhóm test** và **0 nhóm giao train/test**. Các ngưỡng nhóm giá lấy từ train là **2,5**, **3,5** và **4,5 triệu đồng/tháng**.
- Cả sáu đầu ra dưới đây có SHA-256 **trùng hoàn toàn** giữa bản tái tạo và bản gốc. Đã kiểm mã SHA-256 của sáu tệp gốc trước và sau lần chạy.

| Đầu ra | Bằng chứng |
| --- | --- |
| [Dự đoán test](../data/processed/test_predictions.csv) | 6.063 dòng, đúng 2.021 tin cho mỗi phương pháp. |
| [Điểm test](ket_qua_test.csv) | 3 phương pháp trên cùng 2.021 tin và 1.944 nhóm. |
| [Sai số theo nhóm](sai_so_theo_nhom.csv) | 90 dòng, cờ dưới 30 tin, số tin và MAE khớp khi tổng hợp theo nhóm. |
| [Rà ca sai số](ra_soat_sai_so_test.csv) | 10 ca, gồm 5 phần dư dương và 5 phần dư âm. Đã đối chiếu giá, diện tích, khu vực với tệp nguồn lưu. |
| [Giá rao và dự đoán](figures/thuc_te_vs_du_doan.png) | Biểu đồ tái tạo trùng mã SHA-256. |
| [Phần dư](figures/phan_du.png) | Biểu đồ tái tạo trùng mã SHA-256. |

### Chạy lại trên một bản sao

1. Từ thư mục dự án, mở PowerShell và tạo môi trường theo [README](../README.md#cài-đặt). Với tệp mô hình đã lưu, ưu tiên các phiên bản khớp cấu hình trên. Dùng nguồn dữ liệu nội bộ của nhóm.
2. Tạo một bản sao mới gồm `notebooks/danh_gia_mo_hinh.ipynb`, `scripts/build_features.py`, `scripts/standardize_rentals.py`, `reports/tong_hop_cv.csv`, các tệp trong `data/processed/models/` và các tệp đầu vào của trường `sha256` trong `model_config.json`. Giữ nguyên đường dẫn tương đối. Thêm tệp `data/raw/open_datasets/kaggle_hcm_2019/contents/hcm.csv` và thư mục `data/raw/phongtro123/list_checkpoints/` để ô rà 10 ca đọc được hồ sơ nguồn.
3. Mở notebook trong bản sao và **Run All**, với thư mục làm việc tại bản sao hoặc thư mục `notebooks` của bản sao. Cuối notebook kiểm số dòng và nhóm, xác nhận 10 ca và 2 biểu đồ. So sánh sáu đầu ra trong bảng trên với bản gốc trong workspace, ví dụ dùng `Get-FileHash -Algorithm SHA256 -LiteralPath <đường-dẫn-tệp>` trong PowerShell.
4. Nếu điểm hoặc hình được dùng trong báo cáo thay đổi, so phiên bản dữ liệu, tham số mô hình và phạm vi train/validation/test trước khi cập nhật Word hoặc slide.

### Đối chiếu số liệu trong bản trình bày

| Phương pháp | MAE test (đồng/tháng) | RMSE test (đồng/tháng) | R² test |
| --- | ---: | ---: | ---: |
| Trung vị khu vực | 917.625 | 1.195.031 | 0,215 |
| Ridge | 724.261 | 980.394 | 0,472 |
| Random Forest | 681.234 | 928.908 | 0,526 |

Bảng 5 của Word, PDF báo cáo, slide 9 và CSV tái tạo dùng cùng số liệu. Slide 6 ghi riêng **MAE CV 681.213 đồng/tháng**. Slide 10 ghi đúng phạm vi validation cho mức tăng MAE **427.715** và **301.075 đồng/tháng**, và phạm vi test cho hai nhóm **407** và **518** tin. Slide 11 ghi đúng dấu phần dư của T2 và C2. Quy tắc làm tròn giữ MAE/RMSE đến đồng, R² đến ba chữ số và mức giảm MAE đến một chữ số thập phân. [Bảng CV](tong_hop_cv.csv) · [Bảng test](ket_qua_test.csv) · [Truy vết ngày 1–2](truy_vet_so_lieu_va_soan_bao_cao.md)

### Rà tệp và phần còn mở

- PowerPoint, hai PDF, Word, notebook và `DS111_TongKet.pbix` có đường dẫn trong README. Slides chỉ dùng số liệu tổng hợp và mã ca ẩn danh. Nếu chuyển máy demo, mang theo PBIX và hai CSV Power BI để có thể làm mới theo tham số `pDataFolder`. [Hướng dẫn Power BI](huong_dan_powerbi.md)
- Ngày 5 đã rà bốn tệp, đo lượt đọc thử và thao tác ba trang trên bản sao Power BI. Bản cuối còn chờ thông tin nhóm, phân công thật và lượt diễn tập trên laptop sẽ dùng. Tuần 10 chốt theo thông báo lớp, kiểm MAPE và độ phủ thuộc tính. [Biên bản ngày 5](ra_cheo_dien_tap_va_ban_giao.md) [Kế hoạch tuần 8](../docs/ke-hoach/bao-cao-va-thuyet-trinh.md) · [Kế hoạch tuần 10](../docs/ke-hoach/hoan-thien-bao-cao-slide-demo.md)
