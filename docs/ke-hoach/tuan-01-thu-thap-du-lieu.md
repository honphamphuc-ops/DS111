# Tuần 1 · Thu thập và kiểm tra dữ liệu phòng trọ

[Kế hoạch tổng](../ke-hoach-8-tuan.md) · [README dự án](../../README.md) · [Tuần 2 · Làm sạch và chuẩn hóa](tuan-02-lam-sach-chuan-hoa.md)

**Kết quả thực tế** · Tuần 1 bàn giao 5.265 ứng viên Kaggle và 5.000 ứng viên từ đợt thu Phongtro123. Mẫu thử 40 dòng Phongtro123 có trạng thái `pilot_only`. Các bước thu thập Chợ Tốt bên dưới thuộc phương án dự kiến. [Tổng kết tuần 1](../../reports/tong_ket_tuan_01.md) · [Danh mục bàn giao](../../reports/danh_muc_du_lieu_tuan_01.csv)

**Kết quả cuối tuần** · Bàn giao dữ liệu có thể đối chiếu theo mã tin, nguồn, đợt thu thập và phạm vi lấy mẫu. Nhóm phân công người chạy thu thập và người kiểm tra đối chiếu. Dùng ngày 1–5 của tuần làm lịch tương đối. Các đường dẫn tệp và lệnh dưới đây tính từ thư mục gốc `D:\DS111`.

Phạm vi gồm phòng trọ và phòng cho thuê tại TP.HCM, với giá thuê rao theo tháng. Nhà nguyên căn, căn hộ, mặt bằng và tin bán nằm ngoài phạm vi. Chợ Tốt là nguồn chính. Mục tiêu 3.000–10.000 tin trong đề cương tính **sau khi làm sạch và lọc trùng**. Tuần này báo cáo số tin thực thu, độ phủ và tỷ lệ thiếu. [Đề cương DS111](../de-an-ds111.pdf)

## Lịch thực hiện

| Ngày | Đầu vào | Việc phải hoàn thành | Đầu ra |
| --- | --- | --- | --- |
| 1 · Chuẩn bị | Đề cương, README, script Chợ Tốt, Python | Chốt phạm vi, chọn khu vực thử, kiểm tra điều kiện sử dụng nguồn, tạo môi trường và lập bảng ánh xạ dự kiến. | `reports/thu_thap.md` bản đầu và cấu hình thử có ít nhất một khu vực có mã. |
| 2 · Chạy thử | Cấu hình và bộ lọc đã xác nhận | Thu tối đa hai trang ở một khu vực, gộp JSON, kiểm tra các cột và đối chiếu tin thử. | JSON mẫu, hai CSV do `merge` xuất và kết quả đối chiếu thử. |
| 3 · Thu đợt chính | Mẫu thử đạt yêu cầu và danh sách khu vực | Chạy theo cấu hình đã chốt. Ghi số trang, số tin, lỗi và trạng thái theo khu vực. Gộp dữ liệu của đợt. | JSON đợt chính, CSV gộp, `crawl.log` và `reports/nhat_ky_thu_thap.csv`. |
| 4 · Kiểm độ phủ | CSV đợt chính, nhật ký, danh sách khu vực mục tiêu | Thống kê nguồn, khu vực và mức thiếu. Kiểm dấu hiệu chạm trần phân trang. Bổ sung đợt hoặc nguồn hai nếu có căn cứ. | `reports/do_phu_du_lieu.csv`, CSV bổ sung nếu có và danh sách đợt được chọn. |
| 5 · Đối chiếu và bàn giao | Các đợt đã chọn, dữ liệu nguồn, bảng độ phủ | Chọn mẫu đối chiếu, rà sai lệch và chốt hồ sơ bàn giao. | `data/interim/kiem_tra_mau.csv`, `reports/danh_muc_du_lieu_tuan_01.csv` và báo cáo thu thập hoàn chỉnh. |

## Ngày 1 · Chốt nguồn, phạm vi và các trường cần thu

1. Trong `reports/thu_thap.md`, ghi người thực hiện, nguồn, ngày thu, loại tin, khu vực dự kiến và tiêu chí chấp nhận. Kiểm tra điều khoản sử dụng và `robots.txt` của nguồn trước khi thu thập. Nếu nguồn không phù hợp, ghi lý do và chọn bộ dữ liệu nhóm có quyền sử dụng, kèm nguồn gốc, thời điểm và phạm vi.
2. Chọn khu vực có thể đối chiếu vài tin trên trang gốc. Xác nhận danh mục, vùng, mã khu vực, tên tham số lọc, tham số phân trang và đơn vị giá. Tên hiển thị có thể khác khóa lọc. Ghi cả hai để tuần 2 chuẩn hóa.
3. Phương án Chợ Tốt dự kiến dùng tệp `crawl_chotot.py` nằm ngoài repository. Các tham số cần xác nhận khi xét phương án này gồm `BASE`, `BASE_PARAMS`, `DISTRICT_PARAM`, `DISTRICTS` và thông tin liên hệ trong `HEADERS`. Quy trình đã dùng cho đồ án lấy Kaggle và Phongtro123 theo danh mục đầu vào. [Kết quả thu thập thực tế](../../reports/tong_ket_tuan_01.md)
4. Từ thư mục gốc, tạo môi trường nếu chưa có. Ghi phiên bản Python đã dùng và kiểm tra thư viện.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```

Tên trường Chợ Tốt dưới đây là tên script đang dùng hoặc kỳ vọng. Nhóm xác nhận tên thực và độ phủ bằng dữ liệu chạy thử.

| Trường cần thu | Tên dự kiến | Cách xác minh |
| --- | --- | --- |
| Mã tin | `list_id` | So với mã hoặc trang tin gốc. Đọc dưới dạng chuỗi để giữ nguyên mã. |
| Giá thuê rao theo tháng | `price` | So giá hiển thị và ghi đơn vị gốc như VND, triệu VND hoặc văn bản kèm đơn vị. |
| Diện tích | `size` | So diện tích trên tin và xác nhận là diện tích phòng tính bằng m². |
| Khu vực | `district_key`, `area_name`, `ward_name` nếu có | `district_key` do script gắn theo bộ lọc. Kiểm bằng khu vực ghi trên tin. |
| Loại tin | Danh mục hoặc trường loại tin quan sát được | Xác nhận đúng phòng trọ cho thuê. Ghi rõ nếu nhận diện loại tin qua bộ lọc. |
| Tiêu đề, mô tả, địa chỉ | `subject`, `body`, `address` nếu có | Giữ phần cần thiết để lọc trùng và trích tiện nghi. Rà thông tin liên hệ trong văn bản trước khi chia sẻ. |
| Ngày đăng và thời điểm thu | `list_time` nếu có, `scraped_at` | Xác minh định dạng ngày đăng. `scraped_at` do script ghi theo giờ máy và thiếu độ lệch múi giờ, nên ghi múi giờ máy theo đợt. |
| Nguồn và phân đoạn | `source`, `segment`, `price_band` | Đối chiếu cấu hình đã dùng. `price_band` chỉ mô tả điều kiện thu thập. |

## Ngày 2 · Chạy thử và quyết định mở rộng

```powershell
.\.venv\Scripts\python.exe scripts/crawl_chotot.py crawl --test --no-bands
.\.venv\Scripts\python.exe scripts/crawl_chotot.py merge
```

Lệnh thử lấy tối đa hai trang của **khu vực có mã đầu tiên** trong `DISTRICTS`. Với đợt thử mới, kiểm tra `data/raw/chotot/` đã tách dữ liệu cũ. Lệnh `merge` đọc mọi tệp `.json` trực tiếp trong thư mục này, gộp và loại trùng bằng `list_id`.

| Tệp | Nội dung và cách dùng |
| --- | --- |
| `data/interim/chotot_merged.csv` | CSV sau loại trùng theo mã trong đợt. Có thể còn giá/diện tích sai và mất bớt dòng thiếu mã do các giá trị thiếu bị gộp với nhau. Giữ JSON để kiểm ngược. |
| `data/interim/chotot_bad_rows.csv` | Các dòng có giá hoặc diện tích không đổi được thành số dương theo hai cột kiểm tra hiện tại. Các dòng này vẫn xuất hiện trong CSV gộp. Nếu thiếu hẳn một cột, cần kiểm riêng trường đó. |

Kiểm tra cột và mức thiếu bằng lệnh cục bộ sau.

```powershell
@'
import pandas as pd

path = 'data/interim/chotot_merged.csv'
df = pd.read_csv(path, dtype={'list_id': 'string'}, encoding='utf-8-sig')
print('Rows:', len(df))
print('Columns:', df.columns.to_list())
for col in ('list_id', 'price', 'size', 'district_key', 'area_name', 'scraped_at'):
    status = f'{df[col].isna().mean():.1%} missing' if col in df else 'missing column'
    print(col, status)
'@ | .\.venv\Scripts\python.exe -
```

Đối chiếu 5–10 tin, hoặc toàn bộ nếu ít hơn, về mã, loại tin, vị trí, diện tích và giá. Nếu giá lệch có hệ thống, dùng sai đơn vị, ra sai loại tin hoặc sai khu vực, sửa cấu hình hoặc ánh xạ rồi thử lại với dữ liệu riêng của lần thử mới. Mở rộng khi đã có tin phù hợp, đối chiếu được mã tin và xác nhận đơn vị giá, diện tích, khu vực. Ghi kết quả trong `reports/thu_thap.md`.

## Ngày 3 · Chạy đợt chính và quản lý checkpoint

1. Điền các mã khu vực đã xác nhận. Ghi cấu hình hoặc phiên bản script, múi giờ, bộ lọc và mã đợt, ví dụ `chotot-01`.
2. Nếu đợt thử dùng cùng cấu hình và được tính vào đợt chính, giữ checkpoint đã kiểm tra để tiếp tục. Khi đổi bộ lọc hoặc bắt đầu đợt riêng, lưu CSV gộp cũ và chuyển JSON cũ sang thư mục lưu ngoài `data/raw/chotot/` theo mã đợt. Lưu riêng `crawl.log` nếu cần nhật ký riêng cho từng đợt.
3. Chạy lệnh dưới đây. Sau khi chạy, đọc log và ghi trạng thái từng phân đoạn. File checkpoint trống có thể là trang hết tin, nên ghi rõ cách xác minh.

```powershell
.\.venv\Scripts\python.exe scripts/crawl_chotot.py crawl --no-bands
.\.venv\Scripts\python.exe scripts/crawl_chotot.py merge
```

| Tình huống | Xử lý |
| --- | --- |
| Mất mạng hoặc gián đoạn | Đọc log, ghi phần đã thu và chạy lại cùng cấu hình khi nguồn hoạt động. JSON hợp lệ được dùng tiếp làm checkpoint. |
| JSON bị cắt hoặc không đọc được | Lưu tệp lỗi riêng để truy vết, đưa tệp đó ra khỏi thư mục đang gộp rồi chạy lại đúng cấu hình nếu có thể. |
| Chạm trần phân trang | Ghi trạng thái `capped` và phạm vi còn thiếu. Cân nhắc đợt hoặc nguồn bổ sung đã được xác nhận. |
| Gặp 403, 429 hoặc yêu cầu xác minh | Dừng đợt, ghi `blocked` hoặc `limited` và đánh giá lại nguồn. |
| Có lỗi giá hoặc sai loại tin hàng loạt | Cô lập đợt, trở lại bước chạy thử và ghi lý do trong báo cáo. |

Tạo `reports/nhat_ky_thu_thap.csv`. Mỗi dòng ghi một nguồn, một đợt và một phân đoạn. `pages` đếm tệp trang đọc được, `rows` đếm số bản ghi trong các trang trước gộp và `status` ghi trạng thái quan sát được.

```text
source,batch_id,started_at,finished_at,collector_timezone,area_filter,price_filter,pages,rows,status,note
```

## Ngày 4 · Kiểm độ phủ và chọn đợt bàn giao

1. Đếm số trang JSON đọc được, tổng bản ghi trong JSON và số dòng CSV sau gộp của mỗi đợt. Đếm riêng dòng thiếu mã trong JSON. Chỉ tính số lần lặp mã trong các dòng có mã hợp lệ.
2. Tạo `reports/do_phu_du_lieu.csv` theo nguồn, đợt và khu vực. `missing_id` là số dòng thiếu mã trong JSON. `missing_price`, `missing_area`, `missing_location` là số dòng thiếu từng trường trong CSV gộp. Ghi tỷ lệ tương ứng trong báo cáo, chia số dòng thiếu cho tổng số dòng đã kiểm trên cùng tệp. Ghi riêng các khu vực dự kiến mà chưa thu được tin và khu vực có số tin ít.

```text
source,batch_id,area_filter,planned,rows_raw,rows_merged,missing_id,missing_price,missing_area,missing_location,status,note
```

3. Nếu mẫu lệch nhiều về một khu vực, quyết định bổ sung ở vùng phù hợp hoặc ghi giới hạn đại diện. Có thể lưu đầu ra mỗi đợt vào `data/interim/<batch_id>/chotot_merged.csv` để tránh bị ghi đè. Chọn một bản bàn giao duy nhất cho mỗi đợt và giữ đường dẫn trong danh mục.
4. Nếu có Phongtro123, kiểm tra cách nhận dữ liệu, thời điểm, phạm vi, đơn vị và các trường bắt buộc. Lưu ở `data/interim/phongtro123_raw.csv` hoặc bản theo đợt. Khi chỉ có Chợ Tốt, ghi quyết định để tuần 2 chạy theo nhánh một nguồn.

## Ngày 5 · Đối chiếu mẫu và chốt bàn giao

1. Lấy ngẫu nhiên 30–50 tin từ các đợt chọn, hoặc kiểm toàn bộ nếu có ít hơn. Lấy một dòng cho mỗi cặp nguồn–mã tin, ghi seed và phân bổ mẫu theo nguồn hoặc khu vực nếu phù hợp. Đánh dấu riêng các ca được chọn chủ động để tìm lỗi.
2. Mở lại tin gốc và ghi các trường dưới đây vào `data/interim/kiem_tra_mau.csv`. Nếu tin đã gỡ, không mở được hoặc giá đã thay đổi sau thời điểm thu, ghi trạng thái và bằng chứng có thể xác minh.

| Nội dung | Cột cần có |
| --- | --- |
| Định danh và trạng thái | `source`, `source_id`, `batch_id`, `checked_at`, `sample_type`, `source_status` |
| Giá thuê | `stored_price`, `seen_price`, `seen_price_unit`, `price_match` |
| Diện tích và khu vực | `stored_area`, `seen_area`, `area_match`, `stored_location`, `seen_location`, `location_match` |
| Quyết định | `in_scope`, `decision`, `note`. Có thể dùng `match`, `mismatch`, `source_unavailable`, `changed_since_collection`, `needs_review`. |

3. Trong báo cáo, ghi số mẫu chọn, số đối chiếu được và số khớp theo từng trường. Tỷ lệ khớp giá dùng số tin **xác minh được giá** làm mẫu số. Tính tương tự cho diện tích và khu vực. Nếu thấy lỗi có hệ thống, cô lập đợt rồi lấy mẫu kiểm lại sau khi sửa.
4. Tạo `reports/danh_muc_du_lieu_tuan_01.csv`. Mỗi CSV đã chọn có một dòng. Ghi đường dẫn từ gốc dự án và múi giờ tương ứng với thời điểm thu. Dùng `status=selected` cho các tệp tuần 2 sẽ đọc và nêu lý do với các tệp giữ lại để đối chiếu.

```text
source,batch_id,csv_path,raw_path,rows,collected_from,collected_to,timezone,scope,status,note
```

## Nghiệm thu và chuyển sang tuần 2

- [ ] Có ít nhất một CSV được chọn, đọc được bằng pandas và có đường dẫn rõ trong danh mục bàn giao.
- [ ] Có thể truy mỗi đợt về JSON hoặc hồ sơ nguồn, thời điểm, khu vực và đơn vị đo. Ghi rõ số dòng thiếu mã và bằng chứng trong JSON.
- [ ] Có bảng mẫu xác minh và tỷ lệ khớp của giá, diện tích, khu vực. Đã xử lý lỗi hệ thống hoặc bỏ đợt lỗi khỏi danh sách chọn.
- [ ] Có số lượng trước/sau gộp, tỷ lệ thiếu và danh sách khu vực ít hoặc chưa có tin.
- [ ] Đã ghi quyết định dùng một hay hai nguồn. Gói chia sẻ dùng dữ liệu được phép chia sẻ và đã bỏ thông tin liên hệ.

Tuần 2 nhận danh mục, các CSV đã chọn, bảng đối chiếu mẫu và báo cáo thu thập. Giữ bản dữ liệu gốc theo đợt để kiểm tra trong quá trình làm sạch.
