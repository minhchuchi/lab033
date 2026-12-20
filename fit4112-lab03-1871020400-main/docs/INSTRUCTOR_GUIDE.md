# FIT4112 · Điều hành buổi thực hành

| Phút | Hoạt động |
|---:|---|
| 15 | Kiểm tra Lab 2 RFM/K-Means. Hỏi điều gì thay đổi khi đã có nhãn đúng/sai cho từng hàng. |
| 35 | Đưa tình huống dự báo ở t−1. Yêu cầu dự đoán trước: số đo 74 ở t−1 sẽ cho baseline nhãn gì? |
| 40 | Notebook 01. Cho sinh viên lần ngược nguồn của từng cột và giải thích cách chia theo thời gian. |
| 50 | Notebook 02. Sinh viên đối chiếu k và scaling, bảo vệ lựa chọn dựa vào validation. |
| 45 | Notebook 03. Nhóm trao đổi một ca bỏ sót và đọc hai loại nhãn cho cùng một thời điểm. |
| 15 | Chốt cách nộp và câu hỏi chuyển tiếp: MAE nhỏ hơn có đảm bảo giảm số ca bỏ sót? |

## Chuẩn bị và đối chiếu

- Dữ liệu, hàm tiền xử lý và cách lấy 20% cuối được trích nguyên từ `TrangLe1912/fit4112_lab_4` (`src/lab4.py`, blob `pm25_hourly.py` giữ phần dùng chung). Seed mặc định 4112.
- Khi triển khai Lab 04 kế tiếp, có thể ghép dự báo hồi quy với tệp `classification_test_predictions.csv` theo `datetime`. Xác nhận cùng dãy mốc giờ và bộ dữ liệu demo trước khi so sánh. Áp ngưỡng 75 cho dự báo hồi quy rồi tính FN/recall.
- Với lớp cần hỗ trợ, giữ K-NN làm trọng tâm. Dùng cây quyết định độ sâu 3 như câu hỏi mở rộng sau khi nhóm đã giải thích K-NN.
- Trước khi phát, kiểm tra checklist học liệu bằng `python tests/smoke_test.py` rồi chạy ba notebook với kernel `python3`.
