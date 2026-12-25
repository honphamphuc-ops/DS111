# Báo cáo thu thập dữ liệu · Tuần 1

**Cập nhật** · 2026-12-15  
**Múi giờ ghi nhận:** Asia/Ho_Chi_Minh (UTC+07:00)  
**Người thực hiện / rà soát:** Chưa được phân công  
**Trạng thái** · Đã chốt tuần 1. Danh mục bàn giao gồm 5.265 ứng viên Kaggle và 5.000 ứng viên từ đợt thu Phongtro123.

[Tổng kết tuần 1](tong_ket_thu_thap_du_lieu.md) · [Báo cáo đợt thu Phongtro123](thu_thap_phongtro123.md) · [Danh mục bàn giao](danh_muc_nguon_du_lieu.csv)

## Kiểm tra Kaggle và mẫu thử Phongtro123 trong ngày 2–5

Tuần 1 dùng bộ dữ liệu đã công bố để hoàn thành quy trình kiểm tra nguồn, đối chiếu mẫu và bàn giao. Mẫu Phongtro123 được giữ riêng để minh họa lần thử đọc trang. Phạm vi phân tích là giá thuê rao phòng trọ tại TP.HCM trong dữ liệu lịch sử, với tên khu vực theo bản ghi nguồn.

| Ngày | Việc đã thực hiện | Kết quả |
| --- | --- | --- |
| 2 · Kiểm tra cấu trúc và đơn vị | Kiểm tra ZIP giải nén được và `hcm.csv` trong ZIP trùng byte với CSV nguồn. Nối toàn bộ tệp ứng viên về bản gốc theo `source_row`. | 5.265/5.265 dòng khớp mã nội bộ, giá quy đổi, diện tích, khu vực trích từ địa chỉ và ngày đăng theo quy tắc đọc. Mã ứng viên duy nhất, giá và diện tích đều dương. |
| 3 · Chốt bộ dữ liệu | Ghi nguồn, phiên bản, số dòng và mã SHA-256. Chọn dữ liệu Kaggle. Ghi riêng 40 dòng thử từ hai trang Phongtro123. | Kaggle được chọn làm nguồn lịch sử. ZIP gốc và CSV ứng viên giữ theo phiên bản đã xác minh. |
| 4 · Kiểm độ phủ | Đếm dòng theo nhãn khu vực gốc, kiểm tỷ lệ thiếu và xem phân bố theo năm đăng. | 5.265 ứng viên trên 28 nhãn gốc. Có 103 dòng chưa xác định được ngày đăng và 60 dòng gắn cờ giá hoặc diện tích để rà. |
| 5 · Rà mẫu và bàn giao | Lấy 40 dòng ngẫu nhiên rồi chọn thêm 10 dòng gắn cờ ngoài mẫu đầu. Đối chiếu trường dữ liệu với CSV gốc và rà tiêu đề. | Cả 50 dòng khớp giá quy đổi, diện tích và khu vực với CSV gốc. Kiểm tiêu đề phát hiện các ca cần xem lại giá, diện tích hoặc loại hình. |

### Kết quả độ phủ

- Tệp nguồn TP.HCM có 9.733 dòng. Qua sàng lọc tiêu đề, khu vực và giá/diện tích dương còn 5.265 ứng viên, tức 54,1% số dòng gốc. Chênh lệch 4.468 dòng là kết quả của sàng lọc phạm vi và chất lượng ban đầu.
- Bình Thạnh có nhiều ứng viên nhất theo nhãn gốc, với 416 dòng (7,9%), tiếp theo là Gò Vấp 345 và Tân Bình 325. Có năm nhãn chỉ một dòng, trong đó có cách viết khác hoặc lỗi chính tả. Con số 28 đếm nhãn thô và sẽ được rà trong tuần 2. Tệp nguồn có 148 dòng chưa đủ điều kiện nhận diện khu vực theo quy tắc trích hiện tại.
- Từ 2015 đến 2022 có lần lượt 5, 138, 160, 221, 406, 986, 1.101 và 2.145 dòng có ngày đọc được. Trong 5.162 dòng có ngày, 4.232 dòng (82,0%) thuộc 2020–2022. Những ngày nguồn ở dạng tương đối được giữ dưới dạng văn bản gốc và chưa quy đổi khi thiếu mốc thu.
- `rows_raw` và `rows_merged` trong bảng độ phủ lần lượt là số dòng CSV gốc và số ứng viên được chọn ở từng nhãn. `missing_id` đếm dòng gốc thiếu mã tin của nền tảng. Tất cả dòng gốc thuộc trường hợp này. `missing_price`, `missing_area` và `missing_location` áp dụng cho tệp ứng viên, với khu vực chưa trích được ở dữ liệu gốc ghi thành nhóm `UNRESOLVED`.

### Kết quả rà 50 dòng

- Mẫu ngẫu nhiên gồm 40 dòng với seed `42`. Mẫu kiểm bổ sung gồm 10 dòng gắn cờ, sau khi bỏ các mã đã chọn, với seed `43`. Hai mẫu có mục đích khác nhau và các kết quả đọc tiêu đề được ghi riêng.
- Cả **50/50** dòng khớp giá quy đổi, diện tích và nhãn khu vực giữa tệp ứng viên và bản CSV Kaggle. Phép đối chiếu kiểm độ chính xác của việc trích và quy đổi. Bản Kaggle thiếu URL tin nên không có đối chiếu với trang đăng gốc.
- Cả 40 tiêu đề trong mẫu ngẫu nhiên có dấu hiệu là phòng cho thuê. Ba dòng có giá trong tiêu đề khác cột giá hoặc mức khởi điểm, trong đó một dòng còn lệch khoảng diện tích. Trong 10 dòng gắn cờ, phát hiện một tin rao thanh lý dãy trọ và một tin có thể cho thuê nguyên tầng. Các mã và ghi chú nằm trong bảng mẫu để tuần 2 xử lý.
- Tệp mẫu chỉ ghi trường định lượng, nhãn khu vực và lý do đối chiếu. Các trường hợp cần rà được giữ trong CSV ứng viên để tuần 2 ghi nhận quyết định loại, sửa hoặc giữ và đối soát số dòng.

### Hồ sơ bàn giao cho tuần 2

- [Danh mục dữ liệu tuần 1](danh_muc_nguon_du_lieu.csv) có hai tệp `selected`, gồm 5.265 dòng Kaggle và 5.000 dòng Phongtro123. Thời gian thu lịch sử của Kaggle chưa rõ. Ngày tải lại và khoảng ngày đăng nằm ở các cột riêng.
- [Nhật ký thu thập](nhat_ky_thu_thap.csv) ghi lượt tải Kaggle, hai trang thử và đợt thu 473 trang Phongtro123. Dùng cột `rows` trong danh mục bàn giao để tính số dòng ứng viên của từng tệp.
- [Bảng độ phủ](do_phu_du_lieu.csv) và [bảng đối chiếu 50 dòng](../data/interim/kiem_tra_mau.csv) là căn cứ rà địa danh và ca bất thường.
- [CSV ứng viên](../data/interim/kaggle_hcm_room_candidates.csv) là đầu vào tuần 2. Giữ `source_id` hiện có để truy vết, đổi `district_raw` sang nhãn chuẩn sau khi lập bảng ánh xạ và truy `source_row` sang [CSV gốc](../data/raw/open_datasets/kaggle_hcm_2019/contents/hcm.csv) khi cần tiêu đề hoặc địa chỉ. Cờ tuần 1 hỗ trợ rà trùng và làm sạch trong tuần 2.

## Kết quả bàn giao ngày 2026-12-15

- **Mẫu cào trực tiếp** · [phongtro123_pilot.csv](../data/interim/phongtro123_pilot.csv) có 40 bản ghi từ hai trang công khai. Cả hai trang trả HTTP 200. Mỗi trang có 20 thẻ đọc được cả giá thuê theo tháng và diện tích. Tệp có `source`, số trang, định danh tạo từ đường dẫn tin, `price_vnd_month` và `area_m2`. Các định danh đều khác nhau trong mẫu. Một phòng đăng thành nhiều tin vẫn có thể xuất hiện nhiều lần. Tệp phục vụ thử kỹ thuật và chưa được rà loại phòng hoặc đối chiếu từng tin. [Trang 1](https://phongtro123.com/tinh-thanh/ho-chi-minh) · [Trang 2](https://phongtro123.com/tinh-thanh/ho-chi-minh?page=2) · [robots.txt](https://phongtro123.com/robots.txt)
- **Nguồn cho đồ án** · [kaggle_hcm_room_candidates.csv](../data/interim/kaggle_hcm_room_candidates.csv) có 5.265 tin ứng viên được lọc từ [ZIP Kaggle v1 đã xác minh](../data/raw/open_datasets/kaggle_hcm_2019/dataset.zip). Đã kiểm tra mọi `source_row` truy được đến một dòng trong `hcm.csv` và giá, diện tích của các dòng xuất ra khớp với quy đổi từ dữ liệu gốc. Dữ liệu có ngày xác định từ 2015 đến 2022, tập trung vào 2020–2022, phù hợp phân tích lịch sử. Kaggle công bố giấy phép CC0. [Trang Kaggle](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset)
- **Chợ Tốt và Nhà Tốt** · Đã xem được trang danh sách công khai để kiểm tra trường dữ liệu. Điều kiện dùng endpoint cho crawler hiện tại chưa được xác nhận, nên kết quả trực tiếp ở trên đến từ hai trang HTML Phongtro123. [robots.txt Chợ Tốt](https://www.chotot.com/robots.txt) · [robots.txt Nhà Tốt](https://www.nhatot.com/robots.txt)

## Kết quả kiểm tra ngày 2026-12-13

**Kết luận** · Dùng **Vietnam House Rent Dataset v1** từ Kaggle làm nguồn thử cho DS111. CSV đã lọc có **5.265 ứng viên tin phòng trọ TP.HCM**. Bộ dữ liệu phù hợp để thử quy trình phân tích giá thuê lịch sử. Các tin có ngày xác định nằm trong giai đoạn 2015–2022 nên giới hạn này cần đi cùng mọi kết quả.

### Thử truy cập và đọc một số trang

| Nguồn | Thao tác đã thực hiện | Kết quả |
| --- | --- | --- |
| Chợ Tốt và Nhà Tốt | Kiểm tra `robots.txt` của trang chính, Nhà Tốt và gateway. Xem các trang danh sách công khai của TP.HCM, Gò Vấp và Bình Thạnh bằng công cụ duyệt web. | Website có giá theo tháng, diện tích và khu vực. Có tin mang nhãn phòng trọ nhưng tiêu đề mô tả căn hộ hoặc studio. `robots.txt` của Chợ Tốt hạn chế các tham số mà script đang dùng trên tên miền chính. Nhà Tốt cũng hạn chế `page` và `o`. Gateway trả HTTP 404 cho `robots.txt`. Lần thử dùng các trang công khai để khảo sát cấu trúc, chưa gọi endpoint lấy tin của crawler. |
| Phongtro123 | Chạy hai lượt tải HTML tuần tự theo phân trang công khai, cách nhau hai giây, rồi đếm liên kết ở tiêu đề danh sách và kiểm tra dấu hiệu giá theo tháng. | Cả hai trang trả **HTTP 200** và mỗi trang có **20 liên kết dạng tiêu đề danh sách**. Có hiển thị giá theo tháng và diện tích. Kết quả là phép thử đọc trang, chưa phân loại hoặc đối chiếu từng tin. Chỉ lưu các số đếm, trạng thái và đường dẫn trang. |

Nguồn kiểm tra · [robots.txt Chợ Tốt](https://www.chotot.com/robots.txt), [robots.txt Nhà Tốt](https://www.nhatot.com/robots.txt), [quy chế Chợ Tốt](https://trogiup.chotot.com/nguoi-mua/hoat-dong/), [Nhà Tốt TP.HCM](https://www.nhatot.com/thue-phong-tro-tp-ho-chi-minh), [Gò Vấp](https://www.nhatot.com/thue-phong-tro-quan-go-vap-tp-ho-chi-minh), [Bình Thạnh](https://www.nhatot.com/thue-phong-tro-quan-binh-thanh-tp-ho-chi-minh).

Nguồn kiểm tra · [robots.txt Phongtro123](https://phongtro123.com/robots.txt), [quy chế Phongtro123](https://phongtro123.com/quy-che-hoat-dong), [trang 1](https://phongtro123.com/tinh-thanh/ho-chi-minh), [trang 2](https://phongtro123.com/tinh-thanh/ho-chi-minh?page=2).

### Bộ dữ liệu đã tải và tệp dùng để thử

Tải lại bản ZIP chính thức từ API Kaggle và xác nhận tải được qua HTTP 200. Bản tải mới có cùng SHA-256 với bản ZIP đã lưu. `hcm.csv` trong hai bản trùng khớp byte và có **9.733 dòng**. Metadata Kaggle ghi bản **v1**, giấy phép **CC0**, `price` tính bằng triệu VND, `acreage` tính bằng m², `published` có định dạng ngày/tháng/năm và giá `-1` là giá thương lượng. Số dòng thực tế được lấy từ CSV vì mô tả trên Kaggle ghi 5.000. [Trang bộ dữ liệu](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) · [Metadata API](https://www.kaggle.com/api/v1/datasets/view/vanviethieuanh/vietnam-house-rent-dataset)

- Tệp gốc · `data/raw/open_datasets/kaggle_hcm_2019/dataset.zip` và `data/raw/open_datasets/kaggle_hcm_2019/contents/hcm.csv`.
- Tệp thử · `data/interim/kaggle_hcm_room_candidates.csv` (CSV UTF-8 có BOM, 5.265 dòng). Tệp có giá quy đổi sang VND, diện tích, nhãn khu vực theo nguồn và ngày đăng khi đọc được. Tệp chỉ giữ khu vực ở mức quận/huyện/thành phố. Dùng `source_row` để truy dòng dữ liệu trong `hcm.csv` khi cần xem tiêu đề hoặc địa chỉ trong môi trường làm việc của nhóm.
- `source_id` có dạng `hcm-v1-row-00001`, tạo từ số thứ tự dòng dữ liệu trong phiên bản đã xác minh. Định danh này dùng để truy vết nội bộ. Tập gốc thiếu mã tin và URL tin đăng nên cần rà trùng theo thuộc tính và không thể đối chiếu ngược từng tin với trang đăng.

| Bước lọc | Số dòng còn lại |
| --- | ---: |
| Đọc toàn bộ `hcm.csv` | 9.733 |
| Tiêu đề có dấu hiệu phòng trọ/phòng cho thuê | 5.741 |
| Bỏ tiêu đề có dấu hiệu loại hình dễ nhầm | 5.404 |
| Có địa chỉ kết thúc bằng tên TP.HCM và đọc được nhãn khu vực liền trước | 5.306 |
| Có giá và diện tích hữu hạn, dương | **5.265** |

Khi lọc tiêu đề, bỏ dấu, đổi về chữ thường và chuyển dấu câu thành khoảng trắng rồi khớp theo ranh giới từ. Nhóm giữ gồm `phong tro`, `nha tro`, `cho thue phong`, `thue phong`. Nhóm loại gồm `o ghep`, `ky tuc xa`, `sleepbox`, `giuong`, `sang nhuong`, `mat bang`, `nguyen can`, `can ho`, `chung cu`, `tim phong`, `can tim`, `tim thue`. Cách lọc thận trọng có thể bỏ sót tin phòng trọ hợp lệ hoặc còn lẫn tin viết thiếu thông tin.

CSV giữ **28 nhãn khu vực gốc**, có thể gồm nhiều cách viết cho cùng địa bàn. Có **60 dòng** được gắn cờ để xem lại vì giá nằm ngoài 0,5–15 triệu VND hoặc diện tích ngoài 8–80 m², và **103 dòng** có ngày đăng chưa xác định. `price_vnd` là giá nguồn nhân 1.000.000 rồi làm tròn đến đồng. Khi phân tích giá theo tháng, cần ghi giả định đây là giá rao hàng tháng của tin cho thuê và rà thêm nếu tiêu đề thể hiện kỳ tính giá khác. Tệp thử có SHA-256 `0EB71CAE855D4A580CB75801F278FF53B45AE100B62B86150C5FCAAEBD2CD4FB`.

**Bàn giao cho bước thử tiếp theo** · Dùng CSV ứng viên để kiểm schema và tập thử. Giữ `district_raw` làm nhãn gốc, rà giá/diện tích được đánh dấu và xem lại tiêu đề từ tệp nguồn trước khi chốt số tin phòng trọ sau làm sạch. Giữ riêng thống kê thử trên trang trực tiếp và dữ liệu lịch sử khi trình bày nguồn gốc.

## Hồ sơ khảo sát ban đầu ngày 2026-12-12

## Phạm vi dự kiến

- **Mục tiêu:** Tin phòng trọ/phòng cho thuê tại TP.HCM, giá thuê rao theo tháng.
- **Bao gồm:** Phòng trọ và phòng cho thuê có thể xác minh là tin cho thuê.
- **Loại trừ:** Nhà nguyên căn, căn hộ, mặt bằng, tin bán và tin không xác định được loại hình.
- **Nguồn dự kiến ban đầu:** Chợ Tốt; chỉ sử dụng sau khi xác nhận điều khoản và phương thức truy cập phù hợp. Nguồn thay thế được khảo sát ở dưới, chưa được nhóm chấp thuận.
- **Thời gian lấy tin, đợt thu và khu vực thử:** Chưa chốt. Quận 1 chỉ là ứng viên để xem xét; chưa xác nhận danh mục/khu vực hiện hành hay mã lọc.
- **Tiêu chí chấp nhận:** Xác minh được mã tin, tin thuộc phạm vi, giá là giá thuê theo tháng và đơn vị được ghi nhận, diện tích là m², khu vực đối chiếu được với tin gốc; lưu thời điểm và điều kiện thu thập. Không chia sẻ thông tin liên hệ.

## Kiểm tra điều kiện nguồn

Đã kiểm tra [robots.txt của Chợ Tốt](https://www.chotot.com/robots.txt) ngày 2026-12-12. Tệp cho phép truy cập trang nói chung nhưng có các quy tắc `Disallow` cho tham số truy vấn gồm `cg`, `region_v2`, `area_v2`, `price`, `limit` và `o` — các tham số mà cấu hình/script hiện tại dự kiến dùng. `https://gateway.chotot.com/robots.txt` trả về 404; điều này không xác nhận quyền sử dụng endpoint. Hai đường dẫn điều khoản đã thử (`/terms-of-use`, `/dieu-khoan-su-dung`) cũng trả 404, nên điều khoản áp dụng và quyền thu thập tự động vẫn chưa được xác minh.

**Quyết định ngày 1:** Không chạy crawler và không phát sinh request tới endpoint thu thập. Cần xác nhận điều khoản/ủy quyền hoặc chuyển sang bộ dữ liệu mà nhóm có quyền sử dụng trước khi tiếp tục. Không dùng proxy, né giới hạn hay giả định rằng việc xem được tin công khai đồng nghĩa với quyền thu thập tự động.

## Nguồn dữ liệu mở đã khảo sát

| Ứng viên | Thông tin công bố | Mức phù hợp và giới hạn |
| --- | --- | --- |
| [Vietnam House Rent Dataset (Kaggle)](https://www.kaggle.com/datasets/vanviethieuanh/vietnam-house-rent-dataset) | Kaggle hiển thị giấy phép **CC0: Public Domain**. Metadata mô tả `hcm.csv` có 5.000 dòng; bản tải về có **9.733** dòng và các cột `title`, `price`, `published`, `acreage`, `address`. Có 4.274 tiêu đề chứa “phòng trọ”; 231 ngày đăng không parse được, 64 giá `-1`, 8 diện tích không dương. Phát hiện mẫu giống email/điện thoại ở 210 tiêu đề và 1 địa chỉ. | Gần phạm vi TP.HCM và có tiêu đề để lọc phòng trọ, nhưng dữ liệu có ngày từ 2015–2022, không có mã tin và có thể lẫn nhiều loại hình; cần rà dữ liệu liên hệ và địa chỉ trước khi chia sẻ. Tệp đã tải và giải nén để đánh giá, **chưa được chọn làm dữ liệu phân tích**. Trang Kaggle yêu cầu tài khoản tải theo metadata; repo GitHub liên kết không hiển thị giấy phép ở cấp repo, nên dùng bản tải qua Kaggle. |
| [Real Estate in Vietnam (Kaggle)](https://www.kaggle.com/datasets/andyvo1009/real-estate-in-vietnam) | Kaggle hiển thị giấy phép **Apache 2.0**, phát hành tháng 02/2025. Bản tải có `rental_real_estate.csv` (15.124 dòng) và `sale_real_estate.csv` (42.257 dòng). Tệp thuê có 8.288 địa chỉ khớp tên TP.HCM sau chuẩn hóa dấu; gồm `product_id`, `address`, `price`, `area`, `bedrooms_num`, `bathrooms_num`. | Tệp thuê có giá/diện tích dạng chuỗi cần parse, 46 mã `product_id` lặp; thiếu tiêu đề và ngày đăng nên khó lọc riêng phòng trọ và thiếu mốc thời gian. Tệp bán không thuộc phạm vi. Đã tải và giải nén để đánh giá, **chưa được chọn làm dữ liệu phân tích**. |

Hai giấy phép ở trên là thông tin hiển thị trên trang Kaggle; nhóm cần lưu bản ghi giấy phép/nguồn gốc cùng phiên bản đã dùng và xác minh nội dung thực tế trước khi chia sẻ hoặc công bố dữ liệu. Nếu chọn ứng viên đầu, xem xét đổi mục tiêu từ **thu thập mới** sang **đánh giá/làm sạch bộ dữ liệu có sẵn**, ghi rõ dữ liệu cũ và giới hạn đại diện; không trình bày dữ liệu này như một đợt crawl mới.

### Bản tải đã lưu

- `data/raw/open_datasets/kaggle_hcm_2019/dataset.zip` và CSV giải nén trong `contents/`.
- `data/raw/open_datasets/kaggle_vietnam_2025/dataset.zip` và CSV giải nén trong `contents/`.
- SHA-256 `kaggle_hcm_2019/dataset.zip`: `6C53EB04EDE668B52E8513E031A767B50C1D63408EB3BFEE9DBB622E4B28D153`.
- SHA-256 `kaggle_vietnam_2025/dataset.zip`: `390E675E6851F3AFCCC9FEF1D8F1E27305CC07DF353B57F18472A3C55027CCAB`.
- Các tệp nằm dưới `data/raw/` và không được Git theo dõi theo `.gitignore`.

## Cấu hình và ánh xạ dự kiến

`scripts/crawl_chotot.py` hiện có `BASE`, `BASE_PARAMS`, `DISTRICT_PARAM`, `PRICE_PARAM` và `PRICE_FMT` được đánh dấu TODO/chưa xác nhận; toàn bộ giá trị trong `DISTRICTS` đang là `None`. Không điền mã khu vực đoán. Bộ lọc giá sẽ không dùng trong lần thử ban đầu (`--no-bands`); nếu sau này được phép dùng, phải xác minh tham số và định dạng riêng trước.

| Thông tin cần thu | Tên dự kiến trong script/dữ liệu | Cách xác nhận trước khi chấp nhận |
| --- | --- | --- |
| Mã tin | `list_id` | Đọc dạng chuỗi; đối chiếu với mã/trang tin gốc. |
| Giá thuê rao theo tháng | `price` | So với tin gốc; ghi đơn vị gốc và quy tắc đổi về VND/tháng. |
| Diện tích | `size` | So với tin gốc; xác nhận đơn vị m² và diện tích phòng. |
| Khu vực | `district_key`, `area_name`, `ward_name` nếu có | Ghi tên hiển thị và khóa lọc riêng; đối chiếu tin gốc. Mã/khóa lọc chưa xác nhận. |
| Loại tin | Trường loại/danh mục quan sát được | Xác nhận là phòng cho thuê; ghi nếu chỉ dựa vào bộ lọc. |
| Nội dung và vị trí | `subject`, `body`, `address` nếu có | Chỉ giữ trường cần thiết; rà và loại thông tin liên hệ trước khi chia sẻ. |
| Ngày đăng/thời điểm thu | `list_time`, `scraped_at` | Xác nhận định dạng; ghi múi giờ của máy cho từng đợt. |
| Nguồn/phân đoạn | `source`, `segment`, `price_band` | Đối chiếu với cấu hình được phép và nhật ký đợt. |

## Môi trường và kết quả chuẩn bị

- Python: **3.14.5**.
- Đã tạo `.venv`, cài các gói từ `requirements.txt`; `pip check` báo **No broken requirements found**.
- Chưa có JSON Chợ Tốt hoặc CSV trong `data/interim/`; chưa có đợt crawl hay đối chiếu với tin gốc. Hai bộ dữ liệu Kaggle đã tải/giải nén dưới `data/raw/open_datasets/` và kiểm tra cấu trúc, số dòng cùng một số dấu hiệu chất lượng; chưa chuẩn hóa, lọc hoặc chọn làm đầu vào phân tích.
- Chưa thể hoàn tất cấu hình thử có mã khu vực vì mã và tham số phải được xác minh từ nguồn được phép. Cấu hình crawler hiện được giữ nguyên.

## Các mục cần xác nhận theo phương án thu thập ban đầu

1. Người phụ trách và người rà soát.
2. Chọn nguồn: xác minh điều khoản/ủy quyền nếu tiếp tục Chợ Tốt; hoặc chấp thuận một ứng viên Kaggle và điều chỉnh kế hoạch sang dữ liệu có sẵn. Ghi nguồn gốc, phiên bản, thời điểm và phạm vi.
3. Khu vực thử có thể đối chiếu, danh mục và mã lọc hợp lệ, tham số lọc/phân trang, loại tin và đơn vị giá.
4. Sau khi xác nhận đủ các mục trên, cập nhật cấu hình và mới chạy thử giới hạn; kiểm tra mã tin, giá, diện tích, vị trí, loại tin và dữ liệu liên hệ trước khi mở rộng.
