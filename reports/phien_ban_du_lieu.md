# Phiên bản dữ liệu DS111-W02-v1

Ngày 5 đã chốt bộ dữ liệu sau làm sạch và danh sách chia tập cho đồ án giá thuê phòng trọ TP.HCM. Phiên bản gồm **10.119 dòng** thuộc **9.718 nhóm**. Các dòng đã loại hoặc chờ rà trong tuần 2 được lưu trong bảng quyết định. [Bộ dữ liệu](../data/processed/rentals_clean.csv) · [Danh sách train/test](../data/processed/split.csv) · [Bảng rà soát](../data/interim/tin_can_ra_soat.csv)

## Nguồn và cách chia

Hai nguồn đầu vào là 5.265 ứng viên Kaggle và 5.000 ứng viên Phongtro123 có `status=selected`. Sau làm sạch và lọc trùng, bộ chia tập gồm 5.140 dòng Kaggle và 4.979 dòng Phongtro123. [Danh mục nguồn và SHA-256 đầu vào](danh_muc_nguon_du_lieu.csv) · [Báo cáo lọc trùng](loc_trung.md)

Dữ liệu được sắp theo `record_id` trước khi chạy `GroupShuffleSplit(n_splits=1, test_size=0.20, random_state=42)` với khóa `group_id`. Tỷ lệ 20% tính trên số nhóm. Mỗi nhóm được đưa trọn vào một tập. [Mã chia tập](../scripts/split_rentals.py)

| Nguồn | Dòng train | Nhóm train | Dòng test | Nhóm test |
| --- | ---: | ---: | ---: | ---: |
| Kaggle | 4.120 | 3.796 | 1.020 | 943 |
| Phongtro123 | 3.978 | 3.978 | 1.001 | 1.001 |
| **Tổng** | **8.098** | **7.774** | **2.021** | **1.944** |

Tỷ lệ theo số dòng là **80,03% train** và **19,97% test**. Cả hai tập đều có dữ liệu của hai nguồn. Đã kiểm tra mỗi `record_id` xuất hiện một lần trong danh sách chia, mọi `group_id` khớp với bộ sạch và số nhóm giao giữa train/test bằng **0**.

Các nhóm nhiều dòng dựa trên địa chỉ Kaggle nhận diện được. Với Phongtro123, các nhóm cấp tin dùng mã cụm vì tệp thu thập thiếu địa chỉ chi tiết. Phép chia ngẫu nhiên theo nhóm dùng để đánh giá trên hỗn hợp hai nguồn đã thu. Bài toán dự báo cho giai đoạn tương lai cần phép đánh giá theo thời gian riêng.

## Khóa phiên bản và tái lập

Môi trường chạy gồm Python 3.14.5, pandas 3.1.2, NumPy 2.5.5, scikit-learn 1.9.1, SciPy 1.18.1, NetworkX 3.7, RapidFuzz 3.14.7 và Unidecode 1.4.0. Chạy lại các ô Python của notebook theo thứ tự ngày 1–5 để tái lập quy trình. Phiên bản `DS111-W02-v1` được nhận diện bằng các SHA-256 bên dưới. [Notebook đã chạy](../notebooks/lam_sach_va_chia_tap.ipynb) · [Thư viện dự án](../requirements.txt)

| Tệp | SHA-256 |
| --- | --- |
| [Bộ dữ liệu sau lọc trùng](../data/processed/rentals_clean.csv) | `045acbd1327fe1e67ae2c415ad477f18ff3ce1525df9d496f71174e20acc898c` |
| [Danh sách chia tập](../data/processed/split.csv) | `47666b694a7f4d246eca372fd94c8aad1b844272f29fbe954b36c0ed217e8853` |
| [Danh mục đầu vào](danh_muc_nguon_du_lieu.csv) | `aecbb07901488df10d644559e5b6a3dcf6db0cd432c0826d22ca34cc65433ae9` |
| [Nhãn rà cặp trùng](../data/processed/dedup_pairs_labeled.csv) | `bc31848579ff25ab676c699cd16664a104f7c1d0e443c55bedcd143dd339a3b1` |
| [Quy tắc chuẩn hóa](../scripts/standardize_rentals.py) | `508d07c9f6816d0a6d46ae664a6405b38b22169bc2464905619a3d122533582b` |
| [Quy tắc lọc trùng](../scripts/deduplicate_rentals.py) | `2f1b3907591945d9e53c0fae253a1494f341fd51f3befb907821e84a0231d51d` |
| [Quy tắc chia tập](../scripts/split_rentals.py) | `d2c1bde9bd0aa52ecb7f09d00502373a868773fd1d75b25bdf91e8042b89994a` |

Tuần 3 nối `rentals_clean.csv` với `split.csv` theo `record_id`, sau đó chọn `split=train` để phân tích khám phá. Tập `test` được dành cho đánh giá cuối ở tuần 7.
