# Tổng kết tuần 3 · Phân tích khám phá giá thuê phòng trọ

Phân tích dùng **8.098 tin train thuộc 7.774 nhóm** của phiên bản `DS111-W02-v1`. Kaggle có 4.120 tin thuộc 3.796 nhóm và Phongtro123 có 3.978 tin thuộc 3.978 nhóm. Các thống kê mô tả giá rao theo tin. Tập kiểm tra được dành cho đánh giá cuối ở tuần 7. [Hồ sơ phiên bản](phien_ban_du_lieu.md) · [Notebook đã chạy](../notebooks/phan_tich_kham_pha.ipynb)

## Kết quả chính

| Quan sát | Kaggle | Phongtro123 | Bảng và biểu đồ |
| --- | --- | --- | --- |
| Phân bố giá rao theo tháng | Trung vị **3,00 triệu đồng**, P25–P75 là **2,10–3,80 triệu** (4.120 tin). | Trung vị **3,90 triệu đồng**, P25–P75 là **3,00–5,00 triệu** (3.978 tin). | [Thống kê mô tả](eda_tong_quan.csv) · [Phân bố giá](figures/gia_phan_bo.png) |
| Khu vực có giá trung vị cao nhất trong các nhóm có ít nhất 30 tin | Quận 1 (148 tin) và Phú Nhuận (215 tin) cùng **4,00 triệu đồng/tháng**. | Phú Nhuận **5,50 triệu đồng/tháng** (222 tin), tiếp theo là Quận 1 **5,45 triệu đồng/tháng** (126 tin). | [Thống kê theo khu vực](eda_theo_khu_vuc.csv) · [Biểu đồ khu vực](figures/gia_theo_khu_vuc.png) |
| Quan hệ giữa diện tích và giá thuê tháng | Spearman **+0,529** (4.120 tin). | Spearman **+0,615** (3.978 tin). | [Bảng hệ số](eda_quan_he.csv) · [Biểu đồ phân tán](figures/gia_theo_dien_tich.png) |
| Giá/m² theo nhóm diện tích | Trung vị khoảng **166,7 nghìn đồng/m²/tháng** ở nhóm 8 đến dưới 15 m² (496 tin) và **91,7 nghìn** ở nhóm 40–80 m² (157 tin). | Các mức tương ứng là **183,3 nghìn** (201 tin) và **125,0 nghìn** (289 tin). | [Bảng nhóm diện tích](eda_theo_nhom_dien_tich.csv) · [Biểu đồ giá/m²](figures/gia_m2_theo_nhom_dien_tich.png) |

Mỗi nguồn có 23 nhãn khu vực. Trong 46 nhóm nguồn–khu vực, 5 nhóm có dưới 30 tin, gồm 1 nhóm ở Kaggle và 4 nhóm ở Phongtro123. Bảng giữ đủ các nhóm và biểu đồ tô xám nhóm nhỏ. Quận Thủ Đức lịch sử và nhãn Thủ Đức của Phongtro123 được giữ theo quy ước chuẩn hóa tuần 2. [Bảng khu vực đầy đủ](eda_theo_khu_vuc.csv)

Phòng rộng hơn có xu hướng được rao với giá thuê tháng cao hơn, trong khi giá trung vị trên mỗi m² giảm qua bốn nhóm diện tích ở cả hai mẫu. Khi đọc quan hệ với giá/m², cần tính đến việc diện tích đồng thời là mẫu số của biến này. Các hệ số Spearman dùng để mô tả mẫu, trong đó Kaggle có một số tin cùng `group_id`. [Báo cáo ngày 3–4](gia_theo_khu_vuc_dien_tich_va_tien_nghi.md)

## Giới hạn của dữ liệu

- **Kỳ tính giá.** Phongtro123 ghi giá theo tháng. Với Kaggle, kỳ tháng là giả định được lưu bằng `price_period_status=assumed_monthly`. Các số liệu trong báo cáo là giá rao. [Từ điển dữ liệu](tu_dien_du_lieu.csv) · [Nhật ký chuẩn hóa](nhap_va_chuan_hoa_du_lieu.md)
- **Thời kỳ và nguồn.** Ngày đăng đọc được của Kaggle trải từ 2015 đến 2022, với 76/4.120 tin chưa xác định ngày (1,84%). Phongtro123 có ngày đăng từ 2025 đến 2026 ở cả 3.978 tin. Hai mẫu khác thời kỳ, phạm vi tin thu được và cách chọn tin. So sánh mức giá giữa hai mẫu chỉ mô tả phần dữ liệu đã thu. Muốn ước lượng xu hướng thị trường cần dữ liệu theo thời gian có phạm vi lấy mẫu so sánh được. [Bảng theo năm](eda_theo_nam.csv) · [Độ phủ theo nguồn](eda_chat_luong.csv)
- **Tiện nghi.** Trong 3.978 tin Phongtro123, 1.625 tin nhắc nội thất (40,85%), 964 tin nhắc gác lửng (24,23%) và 667 tin nhắc máy lạnh (16,77%). Từ khóa có thể xuất hiện trong câu phủ định. Ô trống nghĩa là chưa rõ. Trên Kaggle, cả 10 trường `_mention` đều chưa có thông tin trong bản chuẩn hóa. [Bảng độ phủ tiện nghi](eda_tien_nghi.csv)

## Bàn giao cho tuần 4

| Trường | Quyết định đề xuất | Căn cứ và cách dùng |
| --- | --- | --- |
| `area_m2`, `district` | Dùng chung trong bộ đặc trưng tối thiểu | Đủ 8.098 giá trị cho mỗi trường. Dùng diện tích theo m² và khu vực dưới dạng phân loại. Giữ nhãn địa bàn tuần 2. Xử lý khu vực mới trong bước mã hóa. |
| `posted_at` | Thử năm hoặc tháng đăng nếu có lúc dự đoán | Có ngày trên 4.044 tin Kaggle và 3.978 tin Phongtro123. Thử trên cùng các khối huấn luyện và xác thực theo `group_id` với bộ tối thiểu. Khi diễn giải kết quả, lưu ý năm đăng có thể phản ánh khác biệt giữa hai nguồn vì các dải năm tách nhau. |
| `ward` | Chỉ cân nhắc thử nghiệm Kaggle | Có phường/xã trên 4.104/4.120 tin Kaggle và 0/3.978 tin Phongtro123. So sánh với bộ tối thiểu trên cùng mẫu Kaggle nếu thử trường này. |
| Các cột `_mention` | Chỉ thử nghiệm Phongtro123 | Giữ hai trạng thái `mentioned` và chưa rõ. So sánh với bộ tối thiểu trên cùng mẫu Phongtro123. Các trường tiện nghi Kaggle hiện chưa có dữ liệu. |
| `source`, `record_id`, `group_id` | Phục vụ đối soát và đánh giá | `source` để xem sai số theo nguồn, `record_id` để nối một-một và `group_id` để chia khối huấn luyện và xác thực. |
| `price_vnd`, `price_raw`, `price_per_m2` và các cờ dựa trên giá | Tách khỏi đầu vào mô hình | Giữ `price_vnd` làm nhãn VND/tháng. Giá gốc, giá/m² và các cờ rà soát dựa trên giá dành cho mô tả hoặc kiểm dữ liệu vì chúng chứa thông tin của mục tiêu. |

Tuần 4 dùng danh sách này để chốt schema và quy tắc xử lý thiếu. Các bước học từ dữ liệu như điền giá trị, chuẩn hóa hoặc học danh mục mã hóa được khớp trên phần huấn luyện của từng fold khi đánh giá. [Bảng chất lượng dữ liệu](eda_chat_luong.csv) · [Kế hoạch tuần 4](../docs/ke-hoach/ky-thuat-dac-trung.md)

## Chạy lại và đối soát

1. Cài thư viện theo README và dùng môi trường Python của dự án. Lần đối soát dùng Python 3.14.5, pandas 3.1.2, NumPy 2.5.5 và Matplotlib 3.11.2. Matplotlib được ghim trong `requirements.txt`. Notebook dùng bộ kết xuất `Agg` để xuất PNG. [Cài đặt](../README.md#cài-đặt) · [Danh sách thư viện](../requirements.txt)
2. Giữ hai CSV đầu vào tuần 2 tại `data/processed/`. Mở `notebooks/phan_tich_kham_pha.ipynb` và chạy toàn bộ ô theo thứ tự nếu môi trường có kernel Python. Có thể dùng lệnh PowerShell bên dưới từ thư mục gốc dự án để chạy bằng `.venv` hiện có. Ô đầu kiểm SHA-256, lọc mã `train` và nối một-một theo `record_id` và `group_id`. [Notebook](../notebooks/phan_tich_kham_pha.ipynb) · [SHA-256 đầu vào](phien_ban_du_lieu.md#khóa-phiên-bản-và-tái-lập)
3. Ô cuối đối chiếu 8.098 mã train, xác nhận các nhóm train và test tách biệt, kiểm cỡ mẫu theo nguồn và đọc lại các tệp xuất. Lần chạy ngày 5 đã thực thi đủ **10 ô mã**, xác nhận **7 CSV và 4 PNG** tạo lại có cùng SHA-256 với bản trước, cùng SHA-256 của hai tệp đầu vào. [Kết quả ngày 1–2](kiem_tra_train_va_phan_bo_gia.md) · [Kết quả ngày 3–4](gia_theo_khu_vuc_dien_tich_va_tien_nghi.md)

```powershell
$env:PYTHONIOENCODING = 'utf-8'
$env:MPLCONFIGDIR = Join-Path (Get-Location) '.venv\mplconfig'
@'
import json
from pathlib import Path

notebook = json.loads(Path('notebooks/phan_tich_kham_pha.ipynb').read_text(encoding='utf-8'))
namespace = {'__name__': '__main__'}
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = ''.join(cell['source'])
        exec(compile(source, cell['id'], 'exec'), namespace)
'@ | .\.venv\Scripts\python.exe -
```
