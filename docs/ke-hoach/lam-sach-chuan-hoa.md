# Tuần 2 · Làm sạch, chuẩn hóa và lọc trùng

[Kế hoạch các giai đoạn](./) · [Tuần 1 · Thu thập dữ liệu](thu-thap-du-lieu.md) · [README dự án](../../README.md)

**Kết quả cuối tuần** · Xuất `data/processed/rentals_clean.csv` và `data/processed/split.csv`. Mỗi dòng trong bộ sạch là một tin đại diện cho một phòng hoặc nhóm tin đã xác minh là trùng. Có thể truy từ dòng đó về nguồn và đợt thu thập, kiểm được lý do loại hay gộp các tin khác và tái lập tập train/test. Các đường dẫn dưới đây tính từ gốc dự án.

**Điều kiện bắt đầu** · Đọc hai dòng `status=selected` trong danh mục tuần 1. Hai tệp đã chốt là `data/interim/kaggle_hcm_room_candidates.csv` với 5.265 dòng và `data/interim/phongtro123_room_candidates.csv` với 5.000 dòng. Gắn `source` theo danh mục để tạo `record_id` từ cặp nguồn và mã tin. [Danh mục bàn giao](../../reports/danh_muc_nguon_du_lieu.csv) · [Tổng kết tuần 1](../../reports/tong_ket_thu_thap_du_lieu.md)

| Nguồn | Ánh xạ cần dùng |
| --- | --- |
| Kaggle | Giữ `price_vnd`, `area_m2` và `posted_at`. Ánh xạ `district_raw` sang `district`. `source_id` là mã nội bộ. Dùng `source_row` để tra tiêu đề và địa chỉ từ `raw_path`. |
| Phongtro123 | Đổi `price_vnd_month` sang `price_vnd` và `posted_at_source` sang `posted_at`. Giữ `area_m2`, ánh xạ `district_raw` sang `district`. `source_id` là mã tin gốc. Các cột `_mention` ghi dấu hiệu được nhắc và ô trống mang nghĩa chưa rõ. |

**Kết quả ngày 1–2** · Đã chuẩn hóa 10.125 ứng viên, đưa 117 dòng vào bảng chờ rà và loại 23 dòng ngoài phạm vi có căn cứ. [Báo cáo bàn giao ngày 1–2](../../reports/nhap_va_chuan_hoa_du_lieu.md) · [Notebook](../../notebooks/lam_sach_va_chia_tap.ipynb)

**Kết quả ngày 3–4** · Đã tìm 187 cặp ứng viên và rà toàn bộ 14 cặp được đề xuất gộp. Có 6 cặp đủ căn cứ để gộp. Bộ sau lọc trùng có 10.119 dòng. [Báo cáo lọc trùng](../../reports/loc_trung.md) · [Thống kê ngày 3–4](../../reports/thong_ke_loc_trung.csv)

**Kết quả ngày 5** · Đã khóa phiên bản `DS111-W02-v1` với 8.098 dòng train và 2.021 dòng test. Số `group_id` giao nhau giữa hai tập bằng 0. [Tổng kết tuần 2](../../reports/tong_ket_lam_sach_du_lieu.md) · [Danh sách chia tập](../../data/processed/split.csv) · [Hồ sơ phiên bản](../../reports/phien_ban_du_lieu.md)

## Lịch thực hiện

| Ngày | Đầu vào | Việc phải hoàn thành | Đầu ra |
| --- | --- | --- | --- |
| 1 · Nhập và ánh xạ | Danh mục tuần 1, CSV được chọn, mẫu đối chiếu | Kiểm tệp, đếm dòng, xác nhận tên và đơn vị từng cột, tạo khóa truy vết. | `notebooks/lam_sach_va_chia_tap.ipynb` và `reports/tu_dien_du_lieu.csv` bản đầu. |
| 2 · Chuẩn hóa và quyết định giữ/loại | Dữ liệu đã ánh xạ, mẫu đối chiếu | Chuẩn hóa giá, diện tích, vị trí, thời gian. Ghi lỗi định dạng, ca cần rà và quyết định xử lý. | `data/interim/rentals_standardized.csv`, `data/interim/tin_can_ra_soat.csv`, `reports/thong_ke_lam_sach.csv` bản đầu. |
| 3 · Tìm ứng viên trùng | Dòng hợp lệ và quy tắc cùng nguồn/khác nguồn | Gom lặp theo mã tin. Sinh cặp gần trùng và lấy mẫu kiểm thủ công. | `data/interim/dedup_candidates.csv` và mẫu gán nhãn nếu có ứng viên. |
| 4 · Xác minh trùng và xuất bộ sạch | Cặp ứng viên, nhãn, dòng hợp lệ | Rà cụm, chốt tin đại diện, lưu ánh xạ gộp và đối soát số dòng. | `data/processed/rentals_clean.csv`, `data/processed/dedup_membership.csv`, `reports/loc_trung.md`. |
| 5 · Chia tập và khóa dữ liệu | Bộ sạch, thông tin nhóm đã xác minh | Chia train/test bằng seed cố định, kiểm rò rỉ nhóm, lưu phiên bản và kiểm chạy lại. | `data/processed/split.csv`, `reports/phien_ban_du_lieu.md` và bộ bàn giao cho tuần 3. |

## Ngày 1 · Đọc dữ liệu có kiểm soát

Nếu cần môi trường để mở notebook và chia tập, chạy từ thư mục gốc các lệnh dưới đây. Nếu đã dùng trình soạn thảo hỗ trợ notebook, chọn kernel Python của `.venv`. Ghi phiên bản thư viện ở cuối tuần. Trong notebook, đặt biến `ROOT` trỏ đến thư mục chứa `README.md` và dùng `ROOT / csv_path` để đường dẫn tệp bàn giao vẫn đúng khi notebook chạy từ thư mục `notebooks/`.

```powershell
.\.venv\Scripts\python.exe -m pip install jupyterlab scikit-learn
.\.venv\Scripts\python.exe -m jupyterlab
```

1. Chỉ đọc các dòng `status=selected` trong danh mục. Kiểm tra tệp tồn tại, đường dẫn thuộc đợt đã ghi và số dòng đọc khớp danh mục. Bảng `kiem_tra_mau.csv` dùng để đối chiếu các ca Kaggle được đánh dấu.
2. Đọc mã tin dạng chuỗi với `dtype={'source_id': 'string'}`. Tạo `ingest_id` từ nguồn, mã đợt và số thứ tự dòng dữ liệu trong tệp. Tạo `record_id` từ `source + '_' + source_id` khi mã tin đã xác minh. Cùng một `record_id` có thể xuất hiện nhiều lần qua các đợt và được xử lý ở ngày 3. Dòng thiếu mã giữ `ingest_id` để rà.
3. Dùng bảng ánh xạ phía trên để đưa hai nguồn về cùng tên cột. Giữ tên khu vực gốc và định dạng ngày ban đầu để đối chiếu. Nếu thiếu cột bắt buộc, kiểm tra tệp nguồn tương ứng và ghi quyết định vào nhật ký làm sạch.
4. Ghi số dòng theo nguồn và đợt, tên cột, định dạng và tỷ lệ thiếu ban đầu. Lập `reports/tu_dien_du_lieu.csv` với `column`, `source`, `source_field`, `type`, `unit`, `nullable`, `rule`, `example`. Các ví dụ lấy từ giá trị đã bỏ thông tin liên hệ hoặc tự tạo để minh họa.

## Ngày 2 · Chuẩn hóa và ghi quyết định xử lý

| Trường | Quy tắc | Kiểm thử hoặc ví dụ |
| --- | --- | --- |
| `price_vnd` | Giá thuê rao mỗi tháng, dạng số nguyên dương. Dựa vào đơn vị đã xác nhận cho từng nguồn. Giá thương lượng, không đọc được, thiếu hoặc không dương cần rà trước khi loại. | `3,5 triệu/tháng` → `3500000`. Giá `3.500.000` chỉ đọc thành `3500000` khi định dạng nguồn dùng dấu chấm ngăn hàng nghìn. `3.5` cần biết đơn vị của nguồn. |
| `area_m2` | Diện tích phòng, dạng số hữu hạn và dương. Chấp nhận dấu thập phân theo định dạng nguồn. Khoảng diện tích hoặc diện tích mơ hồ cần rà. | `18,5 m²` → `18.5`. Với `20–25 m²`, giữ giá trị gốc và kiểm tin trước khi quyết định. |
| `district`, `ward` | Dùng bảng ánh xạ tên khu vực để thống nhất cách viết. Ghi tên gốc và cấp hành chính. Chỉ gộp tên cũ/mới khi bảng ánh xạ có căn cứ. | `Q. 9` và `Quận 9` có thể về cùng một nhãn. Giữ phường trống nếu nguồn thiếu. |
| `posted_at`, `scraped_at` | Phân biệt ngày đăng với thời điểm thu. Xác nhận đơn vị giây/mili giây nếu dữ liệu là epoch. Dùng múi giờ đã ghi trong hồ sơ đợt để diễn giải thời điểm không có độ lệch. Giữ thiếu nếu chưa xác định được. | Cùng một thời điểm từ hai nguồn có thể viết khác nhau. Dùng một định dạng nhất quán và ghi quy ước trong từ điển dữ liệu. |
| `title`, `body`, `address_raw` | Giữ phần cần cho đối chiếu. Tạo bản chuẩn hóa chữ riêng để so khớp và giữ bản phục vụ truy vết trong môi trường làm việc của nhóm. | Dọn khoảng trắng, chuẩn hóa viết tắt địa chỉ. Rà thông tin liên hệ trước khi chia sẻ văn bản. |
| Loại tin và phạm vi | Xác nhận phòng trọ cho thuê tại TP.HCM theo trường loại tin, phạm vi nguồn và nội dung khi cần. | Nhà nguyên căn, căn hộ, mặt bằng, tin bán hoặc ngoài TP.HCM bị loại khỏi bộ dùng cho đồ án. |

Đưa các ca giá ngoài 500.000–15.000.000 VND/tháng hoặc diện tích ngoài 8–80 m² vào hàng chờ rà. Đây là **ngưỡng đánh dấu** từ đề cương. Giữ với ghi chú nếu đối chiếu được là tin hợp lệ. Những ca chưa rõ đơn vị, loại phòng, giá hoặc diện tích sau khi rà được loại khỏi bộ sạch và lưu lý do. Nhóm giữ nội thất, phường hoặc mô tả thiếu ở trạng thái chưa rõ khi các trường bắt buộc vẫn đạt.

Ghi `data/interim/tin_can_ra_soat.csv` theo mẫu dưới đây. Nhiều cờ có thể cùng xuất hiện, nhưng gán một `primary_reason` cho mỗi dòng bị loại để cộng được tổng số dòng. Nếu sửa tay, ghi cả giá trị trước/sau và căn cứ. Lưu quyết định để lần chạy lại có thể áp dụng giống lần trước.

```text
ingest_id,record_id,source,batch_id,issue_flags,primary_reason,decision,field,old_value,new_value,evidence_note,reviewed_at
```

Sau khi áp dụng quyết định, ghi dữ liệu hợp lệ vào `data/interim/rentals_standardized.csv`. Có `record_id`, `ingest_id`, `source`, `source_id`, `batch_id`, `price_vnd`, `area_m2`, `district` và các cột có sẵn như `ward`, `posted_at`, `scraped_at`, `title`, `body`, `address_raw`, `furniture`. Đầu ra này còn có thể chứa tin lặp.

## Ngày 3 · Lọc theo mã tin và tìm ứng viên gần trùng

1. **Tin lặp cùng mã.** Nhóm theo `record_id`. Nếu có nhiều bản chụp hợp lệ, lấy toàn bộ dòng ở lần thu hợp lệ gần nhất để giá và diện tích thuộc cùng bản chụp. Khi hòa, ưu tiên dòng đầy đủ hơn rồi dùng `ingest_id` để kết quả chạy lại giống nhau. Lưu ánh xạ từ `ingest_id` bị gộp đến dòng giữ. Ghi riêng nếu cùng mã có giá hoặc diện tích thay đổi đáng kể.
2. **Ứng viên gần trùng.** So các tin khác mã trong cùng khu vực đã chuẩn hóa và xem thêm địa chỉ, diện tích, giá và văn bản. Có thể dùng chênh diện tích 3% và giá 5% làm ngưỡng tìm ứng viên ban đầu, tính chênh lệch chia cho giá trị lớn hơn của hai tin. Với cùng nguồn, ưu tiên địa chỉ cụ thể và tiêu đề/mô tả có chi tiết giống nhau. Cùng địa chỉ, diện tích và giá có thể là hai phòng trong cùng dãy, nên các cặp kiểu này cần thêm bằng chứng trước khi gộp.
3. **Đối chiếu hai nguồn.** Dùng [script lọc trùng hiện có](../../scripts/dedup_cross_source.py) làm tham chiếu thuật toán. Cấu hình của script dành cho Chợ Tốt và bản Phongtro123 có địa chỉ cùng văn bản. Hai tệp đã chốt có cấu trúc khác, đặc biệt tệp Phongtro123 chỉ lưu thông tin từ thẻ danh sách. Ưu tiên kiểm tin đăng lại trong từng nguồn. Với cặp khác nguồn, cần thêm bằng chứng nhận diện phòng và xét khoảng cách thời gian trước khi gộp. Nếu không có cặp ứng viên, xuất bảng rỗng có đủ tiêu đề cột.
4. Xuất `data/interim/dedup_candidates.csv` với `uid_a`, `uid_b`, `same_source`, `area_diff_ratio`, `price_diff_ratio`, `addr_sim`, `title_sim`, `body_sim`, `proposed_match`, `note`. Hai cột `uid_a` và `uid_b` chứa `record_id` của cặp. Với bộ Kaggle, mã theo dòng chỉ cho biết vị trí trong bản CSV. Dùng tiêu đề, địa chỉ, giá và diện tích để kiểm tin đăng lại trong cùng nguồn.

Lấy ngẫu nhiên tối đa 100 cặp mà quy tắc đề xuất gộp, ghi seed và số lượng theo cùng nguồn/khác nguồn. Rà thêm các cặp khó hoặc các cụm lớn và ghi riêng nhóm kiểm bổ sung. Lưu nhãn vào `data/processed/dedup_pairs_labeled.csv` với `uid_a`, `uid_b`, `same_source`, `label`, `sample_type`, `label_note`. Có thể dùng `1`, `0` và để trống khi thiếu bằng chứng. Giữ cả hai mã để kiểm lại sau mỗi lần sửa ngưỡng.

## Ngày 4 · Chốt cụm trùng và xuất bộ sạch

1. Tính precision trên các cặp được lấy mẫu từ tập **đề xuất gộp** và có nhãn xác định. Công thức là số cặp thực sự trùng chia cho tổng số cặp có nhãn `0` hoặc `1` trong mẫu đó. Ghi riêng nhóm khó được chọn chủ động. Nếu tinh chỉnh nhiều lần, ưu tiên kiểm lại với một mẫu mới khi đủ cặp.
2. Khi có hai nguồn và đủ người rà, chọn tối đa 100 tin của nguồn A rồi tìm thủ công bản trùng trong nguồn B. Trong các cặp trùng đã xác minh được, đếm bao nhiêu cặp được thuật toán ghép để ước lượng recall. Ghi số tin đã rà, số cặp xác minh được và số cặp ghép đúng. Nếu mẫu chưa đủ hoặc không có cặp để tính, ghi `chưa ước lượng được`.
3. Rà các cụm có nhiều hơn hai tin hoặc có chênh lệch đáng kể giữa hai đầu cụm. Trường hợp A giống B và B giống C vẫn cần kiểm lại A với C trước khi gộp cả cụm. Nếu bằng chứng chưa đủ, giữ các phòng riêng và ghi lý do. Chọn một dòng đại diện cho mỗi cụm, ưu tiên bản đầy đủ trường cần dùng, rồi thời điểm thu mới hơn. Ghi tiêu chí đã dùng trong `reports/loc_trung.md`.
4. Lưu `data/processed/dedup_membership.csv` với `ingest_id`, `record_id`, `cluster_id`, `kept_record_id`, `decision`, `reason` cho các dòng hợp lệ đã vào bước lọc trùng. Mỗi tin giữ riêng có cụm một phần tử. Chọn `cluster_id` theo quy tắc tái lập được từ thành viên cụm và lưu cùng phiên bản dữ liệu. `merged_dedup.csv` do script hiện có xuất có thể hỗ trợ đối chiếu. Tệp bàn giao chính là `rentals_clean.csv` sau khi áp dụng quyết định giữ, loại và chọn đại diện trong notebook.
5. Đối soát các số dưới đây. Mỗi dòng bị loại hay gộp chỉ thuộc một nhóm khi cộng tổng. Số đầu vào tính từ các CSV đã chọn, còn số trước `merge` nằm trong báo cáo tuần 1.

```text
so_dong_CSV_da_chon
  = so_dong_bi_loai_khi_lam_sach
  + so_dong_dang_cho_ra
  + so_dong_gop_cung_ma
  + so_dong_gop_gan_trung
  + so_dong_rentals_clean
```

`reports/thong_ke_lam_sach.csv` ghi kết quả chuẩn hóa ngày 1–2. `reports/thong_ke_loc_trung.csv` ghi số dòng đầu vào, gộp và đầu ra của mỗi nguồn trong ngày 3–4. Bảng quyết định giữ lý do cho từng dòng. Với cụm khác nguồn, tính mỗi bản ghi bị gộp vào nguồn ban đầu của nó.

**Schema bàn giao** · `rentals_clean.csv` có `record_id`, `source`, `source_id`, `batch_id`, `cluster_id`, `price_vnd`, `area_m2`, `district`. Có thể giữ thêm các cột đã ánh xạ tạo đặc trưng như `ward`, `furniture`, `title`, `body`, `posted_at` và `scraped_at`. Cột `group_id` dùng khi có bằng chứng các dòng đại diện thuộc cùng cơ sở cho thuê. `record_id` và `cluster_id` duy nhất trong bộ sạch. Giá và diện tích đều hữu hạn và dương. Mỗi địa điểm giữ lại có thể truy về tên gốc hoặc cả vùng đã xác minh.

## Ngày 5 · Chia tập, kiểm tra và khóa phiên bản

1. Sắp bộ sạch theo `record_id` trước khi chia. Nếu mỗi phòng đã còn một dòng và không có nhóm cơ sở cho thuê, dùng `train_test_split(test_size=0.2, random_state=42)`. Nếu có các dòng đại diện cùng cơ sở đã xác minh, dùng `GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)` theo `group_id`. Các dòng riêng lẻ có thể dùng nhóm riêng tạo từ `record_id` với tiền tố phân biệt. Cách chia theo nhóm đặt tỷ lệ theo số nhóm, nên tỷ lệ số dòng có thể lệch 80/20. Ghi cả tỷ lệ dòng thực tế và số nhóm.
2. Lưu đúng một dòng mỗi `record_id` vào `data/processed/split.csv` với `record_id`, `split` (`train` hoặc `test`) và `group_id` khi dùng chia theo nhóm. Kiểm hai tập đều có dữ liệu. Nếu dữ liệu quá ít hoặc chỉ có một nhóm độc lập, ghi hạn chế và đề xuất bổ sung dữ liệu trước khi coi kết quả test là đánh giá độc lập.
3. Kiểm tra tự động các điều kiện dưới đây từ thư mục gốc sau khi đã xuất hai CSV. Cột `group_id`, khi có trong tệp chia tập, phải được điền cho mọi dòng.

```powershell
@'
import numpy as np
import pandas as pd

clean = pd.read_csv('data/processed/rentals_clean.csv', dtype={'record_id': 'string', 'cluster_id': 'string'})
split = pd.read_csv('data/processed/split.csv', dtype={'record_id': 'string', 'group_id': 'string'})
for frame in (clean, split):
    assert frame['record_id'].notna().all() and frame['record_id'].is_unique
assert clean['cluster_id'].notna().all() and clean['cluster_id'].is_unique
for col in ('price_vnd', 'area_m2'):
    values = pd.to_numeric(clean[col], errors='coerce').to_numpy(dtype=float)
    assert np.isfinite(values).all() and (values > 0).all(), col
assert set(clean['record_id']) == set(split['record_id'])
assert split['split'].notna().all() and set(split['split']) == {'train', 'test'}
if 'group_id' in split:
    assert split['group_id'].notna().all()
    assert split.groupby('group_id')['split'].nunique().eq(1).all()
print(split['split'].value_counts().to_string())
'@ | .\.venv\Scripts\python.exe -
```

4. Ghi `reports/phien_ban_du_lieu.md` gồm danh mục đầu vào, số dòng, số nhóm, seed, phiên bản quy tắc, thư viện và đường dẫn hai CSV cuối. Có thể ghi mã SHA-256 để phát hiện thay đổi dữ liệu. Chạy lại notebook từ đầu và kiểm số dòng, cột và phép chia. Nếu về sau sửa dữ liệu hoặc ánh xạ, tạo mốc phiên bản mới và đánh dấu kết quả nào cần chạy lại.

## Nghiệm thu và chuyển sang tuần 3

- [x] Có notebook đọc đúng danh mục và tái lập được đầu ra từ các CSV đã chọn cùng bảng rà soát.
- [x] `rentals_clean.csv` có mã, giá, diện tích, khu vực và nguồn hợp lệ. Mọi quyết định loại hoặc gộp truy được bằng `ingest_id` hoặc `record_id`.
- [x] Số dòng trước và sau làm sạch đối soát được. Báo cáo lọc trùng ghi ngưỡng, số mẫu đã kiểm, precision/recall khi đo được và ca còn chưa rõ.
- [x] Mỗi `record_id` có đúng một nhãn train/test. Các nhóm đã xác minh nằm trọn trong một tập. Đã ghi seed, tỷ lệ thực tế và phiên bản dữ liệu.
- [ ] Tuần 3 dùng `rentals_clean.csv` nối `split.csv` theo `record_id` và chỉ lấy `split=train` để phân tích. Nhóm giữ tập test đến tuần 7.
