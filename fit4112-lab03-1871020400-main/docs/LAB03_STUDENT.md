# FIT4112 · Phiếu thực hành Lab 3

**Chủ đề:** Phân lớp giờ có PM2.5 vượt ngưỡng bằng K-NN  
**Bài nộp:** 3 notebook đã chạy và báo cáo tối đa 2 trang

## A. Đọc dữ liệu và định nghĩa nhãn · 20 điểm

Chạy Notebook 01. Chọn một hàng, ghi giờ dự báo và ý nghĩa ba cột lag. Nhãn 1 ứng với PM2.5 thực đo tại giờ cần dự báo lớn hơn 75 µg/m³. Giải thích vì sao số đo của giờ đó chỉ được dùng để tạo nhãn. Ghi số mẫu và tỷ lệ nhãn 1 của từng tập. Giải thích lý do giữ đúng thứ tự thời gian.

## B. Baseline và chọn cấu hình K-NN · 30 điểm

Chạy Notebook 02. Dự đoán baseline từ số đo gần nhất: gán 1 nếu `lag_1 > 75`. So sánh ít nhất ba giá trị k và hai chế độ chuẩn hóa trên validation. Pipeline phải học tham số chuẩn hóa từ train. Điền cấu hình đã chọn vào ô cuối và giải thích khi nào ưu tiên recall, kể cả khi phải chấp nhận thêm báo động nhầm.

## C. Đánh giá ở giai đoạn tiếp theo · 30 điểm

Chạy Notebook 03 sau khi đã chốt cấu hình. Ghi precision, recall, F1 và số FN của baseline và K-NN trên cùng test. Chọn một giờ có nhãn thực 1 mà ít nhất một cách dự đoán bỏ sót. Dùng đặc trưng và số đo thực tế để phân tích tình huống. Giữ nguyên cấu hình khi viết nhận xét test.

## D. Nối sang hồi quy và báo cáo · 20 điểm

Với cùng một hàng, viết hai nhãn: nhãn phân lớp 0/1 và nồng độ thực đo dùng cho hồi quy. Giải thích tại sao một mô hình có sai số MAE nhỏ vẫn có thể bỏ sót các giờ sát ngưỡng. Nêu một giới hạn của dữ liệu giả lập hoặc dự báo cuốn chiếu một giờ.

**Mở rộng tự chọn:** Huấn luyện cây quyết định với độ sâu giới hạn trên cùng dữ liệu train. So sánh với K-NN trên validation, tập trung vào các trường hợp bỏ sót. Phần này dùng để thảo luận và không làm thay đổi điểm tối đa.

| Tiêu chí | Điểm |
|---|---:|
| A. Nhãn, đặc trưng và chia tập có giải thích | 20 |
| B. Baseline, thí nghiệm và chọn cấu hình trên validation | 30 |
| C. Đánh giá trên test và phân tích một ca bỏ sót | 30 |
| D. Hai dạng nhãn, lập luận nối sang hồi quy và giới hạn | 20 |
| **Tổng** | **100** |
