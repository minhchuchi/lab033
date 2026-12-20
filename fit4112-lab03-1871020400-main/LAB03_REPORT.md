# Lab 3 – Phân lớp giờ có PM2.5 vượt ngưỡng

**Họ tên, MSSV, lớp:** … *(Nguyễn Quang Minh,1871020400,CNTT 18-04)*

## 1. Một hàng và ba tập dữ liệu

Xét hàng đầu tiên (`datetime = 2025-01-02 00:00:00`, giờ cần dự báo $t$):
- Các mốc lag đã biết đến hết giờ $t-1$: `lag_1 = 60.26` µg/m³ ($t-1$: `2025-01-01 23:00`), `lag_3 = 50.96` µg/m³ ($t-3$: `2025-01-01 21:00`), `lag_24 = 28.55` µg/m³ ($t-24$: `2025-01-01 00:00`).
- Số đo thực tại giờ $t$: `y = 58.35` µg/m³ ($\le 75$ µg/m³) $\rightarrow$ nhãn `exceedance = 0`. Số đo `y` chỉ dùng để tạo nhãn, không đưa vào đặc trưng đầu vào vì tại thời điểm $t-1$ giá trị này chưa xảy ra (tránh rò rỉ mục tiêu). Các giờ thiếu số đo thật được lấp bằng `ffill()` để tính lag, không dùng làm nhãn đánh giá (`observed_target = True`).

Ba tập dữ liệu được chia theo đúng thứ tự thời gian (không xáo trộn) để tránh rò rỉ dữ liệu tương lai và khớp kịch bản dự báo thực tế:

| Tập | Từ | Đến | Số mẫu | Tỷ lệ lớp 1 |
|---|---|---|---:|---:|
| Train | `2025-01-02 00:00:00` | `2025-01-23 16:00:00` | 510 | 40.39% |
| Validation | `2025-01-23 17:00:00` | `2025-01-29 02:00:00` | 128 | 41.41% |
| Test | `2025-01-29 03:00:00` | `2025-02-04 23:00:00` | 160 | 48.13% |

## 2. Kết quả validation

Baseline lấy số đo gần nhất (`lag_1 > 75`, gán `0` nếu `lag_1 = 74`) đạt trên validation: Precision `0.7593`, Recall `0.7736`, F1 `0.7664` (`FN = 12`, `FP = 13`).

| $k$ | Chuẩn hóa (`StandardScaler`) | Precision | Recall | F1 | FN |
|---:|:---:|---:|---:|---:|---:|
| 3 | Không | 0.7500 | 0.7925 | 0.7706 | 11 |
| 3 | Có | 0.8000 | 0.7547 | 0.7767 | 13 |
| 5 | Không | 0.7347 | 0.6792 | 0.7059 | 17 |
| **5** | **Có** | **0.8571** | **0.7925** | **0.8235** | **11** |
| 9 | Không | 0.7358 | 0.7358 | 0.7358 | 14 |
| 9 | Có | 0.8235 | 0.7925 | 0.8077 | 11 |

- **Giải thích lựa chọn:** Chọn **`k = 5`, có chuẩn hóa (`StandardScaler` học từ train)** vì đạt Precision, Recall và F1 cao nhất (`0.8235`), đồng thời giảm FN còn 11 và FP còn 7 (tốt hơn cả cây quyết định mở rộng độ sâu 3 với F1 `0.7619`, `FN = 13`). Khi không chuẩn hóa, 3 cột PM2.5 (hàng chục µg/m³) lấn át hoàn toàn `hour_sin`, `hour_cos` ($\in [-1, 1]$) trong khoảng cách Euclidean.
- **Ưu tiên recall:** Trong cảnh báo sức khỏe cộng đồng, bỏ sót giờ ô nhiễm vượt ngưỡng (FN) gây rủi ro trực tiếp hơn báo động nhầm (FP), nên ưu tiên recall khi chi phí FN lớn hơn FP.

## 3. Kết quả test và một ca bỏ sót

Giữ cố định cấu hình `k = 5, scale = True` và huấn luyện lại trên toàn bộ phần trước test (`development = train + validation`, 638 mẫu):

| Phương pháp | Precision | Recall | F1 | FN |
|---|---:|---:|---:|---:|
| Số đo gần nhất | 0.7532 | 0.7532 | 0.7532 | 19 |
| K-NN (`k = 5`, chuẩn hóa) | 0.8052 | 0.8052 | 0.8052 | 15 |

- **Phân tích một ca bỏ sót (`2025-01-29 05:00:00`):** Tại 04:00 ($t-1$), các đặc trưng đã biết gồm `lag_1 = 55.02`, `lag_3 = 61.12`, `lag_24 = 48.66` (µg/m³) cùng `hour_sin = 0.9659`, `hour_cos = 0.2588`. Tuy nhiên nồng độ thực đo tại 05:00 đạt `85.08` µg/m³ (`actual_label = 1`), chênh tới `+30.06` µg/m³ so với `lag_1`. Do cả ba mốc lag quá khứ đều thấp hơn ngưỡng 75 nên cả baseline và K-NN đều dự đoán `0` (bỏ sót).
- **Giới hạn:** Dữ liệu giả lập một trạm chỉ mô phỏng chu kỳ ngày/tuần, một sự kiện cố định và nhiễu Gaussian, thiếu các biến khí tượng (gió, độ ẩm, mưa); ngoài ra dự báo cuốn chiếu 1 giờ chỉ cảnh báo trước 1 giờ nên khó phản ứng kịp khi PM2.5 tăng đột biến.

## 4. Cùng giờ, hai câu hỏi

- Tại `2025-01-29 05:00:00`: nhãn phân lớp là `actual_label = 1` và giá trị hồi quy là `pm25_actual = 85.08` µg/m³. Ở bài hồi quy tiếp theo (Lab 4), dự báo số $\hat{y}$ được chuyển thành dự báo lớp bằng quy tắc ngưỡng: gán `1` nếu $\hat{y} > 75$ µg/m³, ngược lại gán `0`.
- **MAE và bỏ sót gần ngưỡng:** MAE đo sai số tuyệt đối trung bình trên toàn bộ các giờ, nhưng số ca bỏ sót (FN) chỉ quyết định bởi những giờ có giá trị thực sát trên ngưỡng 75 µg/m³ và **chiều sai số**. Một mô hình có MAE nhỏ nhưng thường dự báo thấp hơn thực tế vài µg/m³ quanh vùng 75–78 µg/m³ vẫn tạo ra nhiều FN; ngược lại, mô hình có MAE lớn hơn ở các giờ rất thấp hoặc rất cao nhưng ít dự báo hụt qua mốc 75 µg/m³ có thể cho ít FN hơn.
