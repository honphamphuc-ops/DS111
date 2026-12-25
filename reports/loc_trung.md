# Tuần 2 · Lọc trùng ngày 3–4

Đã kiểm tra **10.125 dòng chuẩn hóa**, gộp **6 tin đăng lại của Kaggle** và xuất **10.119 dòng** cho bước chia tập. Tất cả mã tin đã được đối chiếu với dòng đại diện hoặc cụm một phần tử. [CSV sau lọc trùng](../data/processed/rentals_clean.csv) · [Bảng truy vết](../data/processed/dedup_membership.csv)

| Nguồn | Đầu vào ngày 3 | Gộp cùng mã | Gộp sau rà | Đầu ra ngày 4 |
| --- | ---: | ---: | ---: | ---: |
| Kaggle | 5.146 | 0 | 6 | 5.140 |
| Phongtro123 | 4.979 | 0 | 0 | 4.979 |
| **Tổng** | **10.125** | **0** | **6** | **10.119** |

Đối soát từ 10.265 dòng đã chọn ở tuần 1 gồm 23 tin ngoài phạm vi, 117 tin còn chờ rà, 6 tin được gộp và 10.119 dòng đầu ra. [Số dòng ngày 1–2](thong_ke_lam_sach.csv) · [Số dòng ngày 3–4](thong_ke_loc_trung.csv)

## Tìm và rà các cặp nghi trùng

- **Kaggle** · Tìm được 108 cặp cùng địa chỉ đã chuẩn hóa, với chênh diện tích tối đa 3% và chênh giá tối đa 5%. Có 14 cặp đạt điểm tương đồng tiêu đề ít nhất 90/100 và được đề xuất gộp. Đã rà cả 14, gồm 6 cặp có căn cứ đủ mạnh để xử lý như tin đăng lại và 8 cặp chưa rõ. Những cặp được gộp khớp địa chỉ, giá, diện tích và các chi tiết tiêu đề. Đã rà bổ sung một cặp có tiêu đề dưới ngưỡng và thiếu ngày đăng của một tin.
- **Phongtro123** · Có 79 cặp cùng khu vực, giá và diện tích, ngày đăng cách tối đa 7 ngày và có ít nhất hai tiện nghi được nhắc chung. Đã rà thêm ba cặp có nhiều dấu hiệu chung. Tệp thẻ danh sách thiếu địa chỉ chi tiết và văn bản để nhận diện từng phòng, nên cả 79 cặp được giữ riêng.
- **Giữa hai nguồn** · Các ngày đăng đọc được của Kaggle kết thúc vào tháng 8/2022, còn Phongtro123 bắt đầu vào tháng 10/2025. Hai nguồn cũng khác mức chi tiết về địa chỉ. Chưa có cặp khác nguồn đủ căn cứ để gộp hoặc mẫu tin trùng đã xác minh để tính recall.

Tỷ lệ đề xuất có đủ căn cứ để gộp trong lần rà này là **6/14**. Trong 6 cặp có nhãn xác định, cả 6 mang nhãn trùng. Tám cặp chưa rõ không tham gia mẫu số precision, nên tỷ lệ trên các nhãn đã xác định chỉ mô tả lần rà này. Các nhãn dựa trên thông tin trong bộ đã lưu và chưa được kiểm chứng độc lập với người đăng. [Bảng 187 cặp ứng viên](../data/interim/dedup_candidates.csv) · [Bảng rà và gán nhãn](../data/processed/dedup_pairs_labeled.csv)

## Bàn giao ngày 5

Mỗi dòng trong bộ sau lọc trùng có một `cluster_id` riêng. Có **310 nhóm địa chỉ Kaggle** có từ hai dòng trở lên, gồm 711 dòng, được gắn `group_id` chung để giữ các tin cùng địa chỉ trong một tập khi chia dữ liệu. Các dòng không đủ chi tiết địa chỉ dùng nhóm theo mã cụm. Cách chia theo nhóm giúp hạn chế rò rỉ giữa các tập khi xác định được địa chỉ. [Kế hoạch tuần 2](../docs/ke-hoach/lam-sach-chuan-hoa.md) · [Notebook đã chạy](../notebooks/lam_sach_va_chia_tap.ipynb)
