# FIT4112 – Lab 3: Phân lớp giờ có PM2.5 vượt ngưỡng

**Học phần:** Dữ liệu lớn, Khai phá dữ liệu  
**Đối tượng:** CNTT 18-03, CNTT 18-04 và lớp ghép HTTT 18-01 + CNTT 18-08  
**Hình thức:** Cá nhân · khoảng 200 phút · 3 notebook và báo cáo tối đa 2 trang

> Đến hết giờ t−1, em sẽ cảnh báo giờ t có PM2.5 vượt ngưỡng như thế nào?

Sinh viên dùng K-NN để phân lớp và so sánh với cách lấy số đo gần nhất. Cây quyết định là phần mở rộng tự chọn. Dữ liệu một trạm được sinh tự động bằng cùng mã sinh dữ liệu của bài dự báo PM2.5. Ngưỡng 75 µg/m³ dùng riêng cho bài tập trên dữ liệu giả lập.

## Bắt đầu

Dùng Python 3.11 hoặc 3.12. Sau khi nhận lời mời GitHub, clone **repo riêng được cấp** và mở thư mục đó trong VS Code hoặc JupyterLab.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Chọn kernel của môi trường vừa tạo, rồi chạy các notebook theo thứ tự.

| Notebook | Việc cần làm |
|---|---|
| 01 · Tạo nhãn và chia tập | Đọc ý nghĩa một hàng, xác định nhãn, kiểm tra thứ tự train → validation → test |
| 02 · Baseline và K-NN | Đổi k trên validation, so sánh cách chuẩn hóa, chọn cấu hình và giải thích |
| 03 · Đánh giá và nối sang hồi quy | So sánh hai cách dự đoán trên test, phân tích một ca bỏ sót và chuẩn bị dữ liệu đối chiếu |

[Phiếu thực hành và rubric](docs/LAB03_STUDENT.md) · [Mẫu báo cáo](docs/REPORT_TEMPLATE.md) · [Hướng dẫn giảng viên](docs/INSTRUCTOR_GUIDE.md)

## Nộp bài

Nộp 3 notebook có output và câu trả lời, cùng `LAB03_REPORT.md` hoặc PDF tối đa 2 trang. Chạy `git remote -v` để kiểm tra `origin`, sau đó commit và push vào repo riêng được cấp. Giữ các tệp dữ liệu sinh tự động ở máy làm bài.

## Liên kết với bài dự báo

Hai bài dùng một bộ dữ liệu mẫu, cùng đặc trưng và cùng tập test 20% cuối. Ở đây, nhãn là 0 hoặc 1. Ở bài sau, nhãn là nồng độ PM2.5 thực đo tại chính giờ đó. Tệp `data/processed/classification_test_predictions.csv` giúp ghép kết quả theo `datetime` khi thực hành [Dự báo PM2.5](https://github.com/TrangLe1912/fit4112_lab_4).
