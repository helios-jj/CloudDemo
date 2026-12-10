# Demo: nhận diện mã nguồn do sinh viên tự viết (Nhóm 11, Điện toán đám mây)

Dịch vụ web phân loại tệp trong kho mã thành PROJECT / VENDORED / GENERATED / REVIEW
(luật đường dẫn + dấu hiệu đầu tệp + Random Forest).

**Lưu ý:** mô hình trong bản demo được huấn luyện trên dữ liệu mô phỏng để chạy được ngay (xem [DATA.md](DATA.md)).
Kết quả thực nghiệm của đề tài cần dùng bộ dữ liệu gán nhãn thật.

- Bản demo đang chạy: https://clouddemo-i46b.onrender.com
- Quy trình: GitHub → GitHub Actions (pytest, build Docker, kiểm tra `/health`) → Render

## Yêu cầu

Python 3.12, `git` (để phân tích kho qua URL). Docker là tùy chọn.

## Cài đặt và chạy

    pip install -r requirements.txt
    cd app && python main.py          # http://localhost:8080

## Chạy test

    pip install pytest
    pytest -q

## Huấn luyện lại mô hình

    python train.py

## Chạy bằng Docker

    docker build -t code-origin .
    docker run -p 8080:8080 code-origin

## Gọi API

    curl http://localhost:8080/health
    curl -X POST http://localhost:8080/analyze -H "Content-Type: application/json" -d "{\"repo_url\":\"https://github.com/pallets/flask\"}"
    curl -F "file=@repo.zip" http://localhost:8080/analyze

`/analyze` nhận URL kho GitHub hoặc GitLab công khai, hoặc tệp ZIP tối đa 50 MB.

## Triển khai lên Render

1. Đưa mã lên GitHub (repo công khai).
2. Trên Render chọn **New, Web Service**, kết nối repo này, chọn môi trường **Docker**.
3. Chọn gói Free, vùng Singapore, bấm **Deploy**. Render cấp địa chỉ HTTPS.
4. Mỗi lần đẩy lên nhánh `main`, Render tự triển khai lại.

Gói Free tự ngủ khi lâu không có truy cập, lần mở đầu có thể chậm khoảng một phút.

## Cấu trúc thư mục

    app/                 ứng dụng web (main.py) và bộ phân loại (classifier.py)
    tests/               kiểm thử tự động (pytest)
    train.py             huấn luyện và đánh giá mô hình trên dữ liệu mô phỏng
    DATA.md              mô tả dữ liệu huấn luyện
    AI_USE.md            khai báo sử dụng công cụ AI
    Dockerfile           đóng gói ứng dụng
    .github/workflows/   quy trình CI

## Thành viên và phần việc

| Thành viên | MSSV | Phần việc |
|---|---|---|
| Lê Thanh Sang | 2324802010335 | Ứng dụng web, Dockerfile, CI, triển khai Render, README, AI_USE.md |
| Lương Tiến Dũng | 2324802010180 | Script huấn luyện và mô tả dữ liệu (`train.py`, `DATA.md`) |
| Ôn Hoàng Khải | 2324802010246 | Kiểm thử bộ luật (`tests/test_rules.py`) |

Giảng viên hướng dẫn: ThS. Nguyễn Đình Thọ.
