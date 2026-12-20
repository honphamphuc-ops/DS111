# Tuần 5 · Lựa chọn mô hình dự đoán giá thuê phòng trọ

**Chọn Random Forest** với 200 cây, độ sâu tối đa 16, tối thiểu 5 mẫu ở mỗi lá, `max_features=1.0` và seed `42`. Cấu hình có MAE trung bình **681.213 đồng/tháng** trên 5 fold theo `group_id`, giảm **224.483 đồng/tháng (24,8%)** so với mốc trung vị theo khu vực và thấp hơn Ridge khoảng **24.716 đồng/tháng**. [Tổng hợp kiểm định chéo](tong_hop_cv.csv) · [Hồ sơ cấu hình](../data/processed/models/model_config.json)

## Ngày 4 · Kết quả kiểm định chéo

So sánh trên cùng 8.098 tin train thuộc 7.774 nhóm của `DS111-W02-v1`. Ridge và Random Forest dùng `area_m2` và `district`. Pipeline được khớp lại trong phần huấn luyện của mỗi fold. Mốc cơ sở tính trung vị theo khu vực từ cùng phần huấn luyện. Ngày 3 đã chạy sáu cấu hình Random Forest trên năm fold để có đủ kết quả chọn mô hình. [Danh sách fold](../data/processed/train_folds.csv) · [Kết quả chi tiết của 11 cấu hình](ket_qua_cv.csv)

| Phương pháp và cấu hình tốt nhất | MAE trung bình (đồng/tháng) | Độ lệch chuẩn MAE (đồng/tháng) | RMSE trung bình (đồng/tháng) | R² trung bình |
| --- | ---: | ---: | ---: | ---: |
| Random Forest · `max_depth=16`, `min_samples_leaf=5` | **681.213** | 14.182 | 919.716 | 0,551 |
| Ridge · `alpha=0.1`, `solver='lsqr'`, có hệ số chặn | 705.929 | 16.698 | 951.381 | 0,519 |
| Trung vị khu vực · dự phòng bằng trung vị phần huấn luyện | 905.695 | 13.824 | 1.175.496 | 0,266 |

Các chỉ số trung bình cho năm fold có trọng số bằng nhau. Độ lệch chuẩn là độ lệch chuẩn mẫu của năm MAE. Random Forest có MAE thấp hơn Ridge trên cả năm fold. Hai cấu hình Random Forest tiếp theo chỉ cao hơn khoảng 170 và 183 đồng/tháng, nên thứ hạng đó dựa trên quy tắc chọn theo MAE trung bình. Các điểm trên dùng để chọn cấu hình. Tuần 7 sẽ đo sai số cuối trên 2.021 tin test. [Bảng MAE theo fold](ket_qua_cv.csv) · [Hồ sơ phiên bản](phien_ban_du_lieu.md)

| Fold | Số tin validation | Trung vị khu vực | Ridge | Random Forest |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1.620 | 917.336 | 726.145 | 696.101 |
| 2 | 1.620 | 888.294 | 680.812 | 660.698 |
| 3 | 1.620 | 903.058 | 703.832 | 675.658 |
| 4 | 1.619 | 921.809 | 714.270 | 692.663 |
| 5 | 1.619 | 897.978 | 704.584 | 680.942 |

MAE từng fold trong bảng tính theo đồng/tháng và làm tròn đến đồng. Tệp dự đoán có **24.294 dòng**, tương ứng một dự đoán ngoài fold cho mỗi mã train và mỗi phương pháp đã chốt. Phần dư được tính bằng giá thật trừ giá dự đoán. [Dự đoán ngoài fold](../data/processed/cv_predictions.csv)

## Ngày 5 · Lưu và bàn giao mô hình

Đã khớp lại ba phương pháp trên toàn bộ 8.098 tin train. Bảng trung vị lưu giá dự phòng cho khu vực thiếu hoặc mới. Hai tệp `.joblib` chứa cả tiền xử lý và mô hình. Tệp cấu hình ghi thứ tự cột, tham số, phiên bản thư viện và SHA-256 của các đầu vào, bảng fold, dự đoán ngoài fold và mô hình đã lưu. [Mốc trung vị](../data/processed/models/district_median.json) · [Pipeline Ridge](../data/processed/models/ridge.joblib) · [Pipeline Random Forest](../data/processed/models/random_forest.joblib)

Một phiên Python mới đã nạp cả ba phương pháp và đối chiếu dự đoán trước và sau khi lưu. Ca kiểm gồm bốn tin train và một khu vực giả lập, chỉ dùng `area_m2` và `district`. [Notebook đã chạy](../notebooks/05_mo_hinh.ipynb)

- **Tuần 6** dùng cấu hình Random Forest, danh sách fold và dự đoán ngoài fold để tái tạo mô hình trên phần huấn luyện của mỗi fold và đo độ quan trọng trên validation. [Kế hoạch tuần 6](../docs/ke-hoach/tuan-06-giai-thich-mo-hinh.md)
- **Tuần 7** dùng ba tệp mô hình đã khớp trên toàn bộ train để đánh giá cùng tập test. [Kế hoạch đánh giá cuối](../docs/ke-hoach-8-tuan.md#tuần-7--đánh-giá-kết-luận-và-hạn-chế)

## Chạy lại

Mở `notebooks/05_mo_hinh.ipynb` với môi trường Python của dự án và chạy toàn bộ ô theo thứ tự. Có thể chạy mã của notebook từ PowerShell ở thư mục gốc dự án bằng `.venv` hiện có.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
@'
import json
from pathlib import Path

notebook = json.loads(Path('notebooks/05_mo_hinh.ipynb').read_text(encoding='utf-8'))
state = {'__name__': '__main__'}
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        exec(compile(''.join(cell['source']), cell['id'], 'exec'), state)
'@ | .\.venv\Scripts\python.exe -
```
