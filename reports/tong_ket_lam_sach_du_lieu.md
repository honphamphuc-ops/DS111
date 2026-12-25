# Tổng kết tuần 2 · Làm sạch, lọc trùng và chia tập

**Đề tài** · Phân tích và dự đoán giá thuê phòng trọ tại TP.HCM từ dữ liệu tin đăng trực tuyến.

Tuần 2 đã chuẩn hóa dữ liệu Kaggle và Phongtro123, rà các tin ngoài phạm vi, lọc tin đăng lại và chia tập theo nhóm. Phiên bản bàn giao **`DS111-W02-v1`** có **10.119 dòng** và **9.718 nhóm**. [Bộ dữ liệu bàn giao](../data/processed/rentals_clean.csv) · [Hồ sơ phiên bản](phien_ban_du_lieu.md)

## Kết quả làm sạch và lọc trùng

| Nguồn | Đầu vào | Loại ngoài phạm vi | Chờ rà | Gộp tin đăng lại | Bàn giao |
| --- | ---: | ---: | ---: | ---: | ---: |
| Kaggle | 5.265 | 23 | 96 | 6 | 5.140 |
| Phongtro123 | 5.000 | 0 | 21 | 0 | 4.979 |
| **Tổng** | **10.265** | **23** | **117** | **6** | **10.119** |

- **Ngày 1–2** · Đối chiếu hai tệp nguồn, tạo mã tin theo nguồn và chuẩn hóa giá, diện tích, địa bàn, ngày đăng. Đưa 117 dòng vào bảng chờ rà, chủ yếu do giá hoặc diện tích ngoài khoảng tham chiếu, giá lệch với tiêu đề hoặc loại phòng chưa rõ. 23 dòng bị loại có dấu hiệu rõ là ngoài phạm vi, như tin bán dãy trọ, ký túc xá hoặc thuê theo giờ. [Báo cáo ngày 1–2](nhap_va_chuan_hoa_du_lieu.md) · [Bảng rà soát](../data/interim/tin_can_ra_soat.csv)
- **Ngày 3–4** · Tìm được 187 cặp nghi trùng và rà toàn bộ 14 cặp được đề xuất gộp. Có 6 cặp Kaggle đủ căn cứ để xử lý như tin đăng lại. Giữ riêng các tin trong 79 cặp nghi trùng Phongtro123 vì thiếu địa chỉ hoặc chi tiết nhận diện từng phòng. [Báo cáo lọc trùng](loc_trung.md) · [Bảng truy vết quyết định](../data/processed/dedup_membership.csv)

## Chia tập và bàn giao

Ngày 5 dùng `GroupShuffleSplit` với seed `42`. Mỗi mã tin xuất hiện đúng một lần trong danh sách chia. Số `group_id` giao giữa hai tập bằng **0**. Chạy lại notebook tái lập được các tệp đã bàn giao. [Notebook đã chạy](../notebooks/lam_sach_va_chia_tap.ipynb) · [Danh sách chia tập](../data/processed/split.csv)

| Tập | Số dòng | Tỷ lệ theo dòng | Số nhóm |
| --- | ---: | ---: | ---: |
| Train | 8.098 | 80,03% | 7.774 |
| Test | 2.021 | 19,97% | 1.944 |
| **Tổng** | **10.119** | **100%** | **9.718** |

**Lưu ý khi phân tích** · Kaggle và Phongtro123 thuộc hai giai đoạn khác nhau. Khi so sánh giá, giữ thông tin nguồn và năm đăng. Kỳ tính giá theo tháng của Kaggle là giả định đã ghi trong dữ liệu. Với Phongtro123, ô tiện nghi trống mang nghĩa chưa có thông tin và các nhóm chủ yếu dựa trên mã tin vì địa chỉ chi tiết còn thiếu. Mẫu Phongtro123 40 dòng giữ trạng thái `pilot_only` để tham chiếu kết quả thử kỹ thuật. [Từ điển dữ liệu](tu_dien_du_lieu.csv) · [Danh mục nguồn](danh_muc_nguon_du_lieu.csv)

Tuần 3 nối bộ sạch với danh sách chia theo `record_id` và dùng **8.098 dòng train** để phân tích khám phá. Tập **test** được dành cho đánh giá cuối ở tuần 7. [Hồ sơ bàn giao](phien_ban_du_lieu.md) · [Kế hoạch tuần 3](../docs/ke-hoach/phan-tich-kham-pha.md)
