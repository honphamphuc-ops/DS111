# DS111 · Phân tích và dự đoán giá thuê phòng trọ tại TP.HCM

Đồ án phân tích giá thuê rao theo khu vực và diện tích, rồi ước lượng giá thuê theo tháng từ **diện tích phòng** và **khu vực**. Dữ liệu kết hợp tin đăng Kaggle và Phongtro123. Quy trình gồm chuẩn hóa, lọc trùng, chia dữ liệu theo nhóm, phân tích khám phá, huấn luyện, đánh giá và tổng hợp kết quả trên Power BI.

## Kết quả trên tập kiểm tra

Phiên bản `DS111-W02-v1` có **10.119 tin sạch**. Dữ liệu được chia theo `group_id` thành **8.098 tin train** để phân tích, kiểm định chéo và huấn luyện, cùng **2.021 tin test** thuộc **1.944 nhóm** để đánh giá cuối. Số nhóm giao giữa hai tập bằng 0. [Hồ sơ dữ liệu](reports/phien_ban_du_lieu.md)

| Phương pháp | MAE (đồng/tháng) | RMSE (đồng/tháng) | R² | MAPE |
| --- | ---: | ---: | ---: | ---: |
| Trung vị khu vực | 917.625 | 1.195.031 | 0,215 | 32,39% |
| Ridge | 724.261 | 980.394 | 0,472 | 25,20% |
| **Random Forest** | **681.234** | **928.908** | **0,526** | **23,92%** |

Random Forest được chọn theo MAE trung bình trên **5 fold kiểm định chéo của tập train**. Trên test, mô hình giảm MAE **25,8%** so với trung vị khu vực. MAPE của Random Forest ở nhóm dưới 2,5 triệu đồng/tháng là **54,65%** trên 407 tin. [Kết quả CV](reports/tong_hop_cv.csv) · [Điểm test](reports/ket_qua_test.csv) · [MAPE theo nhóm giá](reports/tuan_10/mape_test.csv)

![Trung vị giá thuê trên mỗi mét vuông theo nhóm diện tích trên tập train](reports/figures/gia_m2_theo_nhom_dien_tich.png)

Trung vị giá/m² giảm qua bốn nhóm diện tích ở cả hai nguồn. Kết quả đo **giá rao** trong hai mẫu có kỳ đăng khác nhau. Độ phủ tiện nghi và độ đại diện của mẫu giới hạn phạm vi áp dụng của mô hình. [Kết luận và hạn chế](reports/ket_luan_va_han_che.md) · [Độ phủ thuộc tính](reports/tuan_10/do_phu_thuoc_tinh.csv)

## Nguồn dữ liệu

| Nguồn | Kỳ đăng quan sát được | Ứng viên | Tin sạch |
| --- | --- | ---: | ---: |
| [Vietnam House Rent Dataset (Kaggle)](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) | 2015–2022 | 5.265 | 5.140 |
| [Phongtro123](https://phongtro123.com/tinh-thanh/ho-chi-minh) | 2025–2026 | 5.000 | 4.979 |

Quy trình chọn các tin có dấu hiệu cho thuê phòng, chuẩn hóa giá về đồng/tháng và diện tích về m². Mẫu kỹ thuật Phongtro123 40 dòng được lưu riêng, ngoài lô dữ liệu dùng để huấn luyện. [Danh mục nguồn](reports/danh_muc_nguon_du_lieu.csv) · [Nhật ký thu Phongtro123](reports/thu_thap_phongtro123.md)

## Cấu trúc repository

| Đường dẫn | Nội dung |
| --- | --- |
| [`notebooks/`](notebooks) | Sáu notebook từ làm sạch và chia tập đến đánh giá mô hình. |
| [`scripts/`](scripts) | Thu thập, chuẩn hóa, lọc trùng, chia tập, xuất Power BI và kiểm tra bổ sung. |
| [`reports/`](reports) | Bảng kết quả tổng hợp, biểu đồ và dự án nguồn Power BI. |
| [`docs/`](docs) | Đề cương và [kế hoạch từng giai đoạn](docs/ke-hoach). |
| `data/` | Dữ liệu cục bộ theo các bước `raw`, `interim`, `processed`. Git bỏ qua thư mục này. |

## Cài đặt và tái lập

Từ thư mục gốc dự án, chạy trong PowerShell. Môi trường dùng để kiểm kết quả là **Python 3.14.5** với **scikit-learn 1.9.1**. Khi nạp pipeline đã lưu, dùng phiên bản thư viện trong hồ sơ mô hình. [Thư viện](requirements.txt) · [Biên bản tái lập](reports/kiem_tra_tai_lap.md)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

1. **Đặt đầu vào cục bộ.** Để chạy từ bước chuẩn hóa, chuẩn bị `data/interim/kaggle_hcm_room_candidates.csv` và `data/interim/phongtro123_room_candidates.csv`. Giữ tệp `hcm.csv` nguồn Kaggle và checkpoint Phongtro123 tại các đường dẫn trong danh mục nếu cần rà nguồn. [Danh mục đầu vào](reports/danh_muc_nguon_du_lieu.csv)
2. **Chạy các notebook theo thứ tự.** [Làm sạch và chia tập](notebooks/lam_sach_va_chia_tap.ipynb) → [EDA](notebooks/phan_tich_kham_pha.ipynb) → [Đặc trưng](notebooks/ky_thuat_dac_trung.ipynb) → [Mô hình](notebooks/huan_luyen_mo_hinh.ipynb) → [Giải thích](notebooks/giai_thich_mo_hinh.ipynb) → [Đánh giá](notebooks/danh_gia_mo_hinh.ipynb).
3. **Tái lập từ phiên bản đã chốt.** Nếu đã có dữ liệu `DS111-W02-v1` và các mô hình được lưu ở `data/processed/models/`, dùng danh sách đầu vào trong biên bản rồi chạy notebook đánh giá trên bản sao. Đối chiếu 6.063 dòng dự đoán, 3 dòng điểm test, 90 dòng sai số theo nhóm, 10 ca rà nguồn và hai biểu đồ. [Chi tiết cách chạy](reports/kiem_tra_tai_lap.md)
4. **Tính lại MAPE và độ phủ.** Sau khi có dự đoán test, chạy lệnh dưới đây để xuất các bảng tổng hợp vào thư mục làm việc cục bộ.

```powershell
.\.venv\Scripts\python.exe .\scripts\audit_mape_and_coverage.py --output-dir .\.venv\kiem-tra-tuan10
```

## Mở báo cáo Power BI

Dùng dữ liệu sạch, danh sách chia và dự đoán test cục bộ để xuất hai CSV. Mở [dự án Power BI](reports/DS111_TongKet.pbip) trong Power BI Desktop, đặt `pDataFolder` tới `data/processed/powerbi/` trên máy hiện tại rồi chọn **Refresh**. Hai thư mục đi cùng tệp `.pbip` chứa định nghĩa báo cáo và mô hình dữ liệu.

```powershell
.\.venv\Scripts\python.exe .\scripts\export_powerbi.py
```

Dashboard gồm **Giá theo khu vực**, **So sánh mô hình** và **Sai số theo nhóm**. Có thể dựng một bản PBIP mới ở thư mục cục bộ bằng [script dựng dự án](scripts/build_powerbi_project.py).

## Phạm vi chia sẻ

Repository được chuẩn bị để chia sẻ mã nguồn, notebook, dự án nguồn Power BI và kết quả tổng hợp. Dữ liệu tin đăng, tệp mô hình, bản Power BI có dữ liệu nạp sẵn, cache, tệp môi trường và hồ sơ nộp bài được lưu cục bộ theo [`.gitignore`](.gitignore).
