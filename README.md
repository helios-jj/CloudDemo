# Demo: nhận diện mã nguồn do sinh viên tự viết (Nhóm 11, Điện toán đám mây)

Dịch vụ web phân loại tệp trong kho mã thành PROJECT / VENDORED / GENERATED / REVIEW
(luật đường dẫn + dấu hiệu nội dung + Random Forest). **Lưu ý:** mô hình trong bản demo được huấn luyện
trên dữ liệu mô phỏng để chạy được ngay; kết quả thực nghiệm của đề tài cần dùng bộ dữ liệu gán nhãn thật.

## Chạy cục bộ
    pip install -r requirements.txt
    cd app && python main.py          # http://localhost:8080

## Chạy bằng Docker
    docker build -t code-origin .
    docker run -p 8080:8080 code-origin

## Gọi API
    curl -X POST http://localhost:8080/analyze -H "Content-Type: application/json" -d "{\"repo_url\":\"https://github.com/pallets/flask\"}"
    curl -F "file=@repo.zip" http://localhost:8080/analyze

## Triển khai lên Google Cloud Run (cần gcloud, đã đăng nhập)
    gcloud run deploy code-origin --source . --region asia-southeast1 --allow-unauthenticated --memory 1Gi

## Triển khai lên máy ảo (AWS EC2 / Azure VM / GCE)
    sudo apt update && sudo apt install -y docker.io git
    git clone <repo-cua-nhom> && cd <repo> && sudo docker build -t code-origin .
    sudo docker run -d --restart unless-stopped -p 80:8080 code-origin
Mở cổng 80 (Security Group / NSG) rồi vào http://<IP-công-khai>/.

## Kịch bản demo 5 phút
1. Cho thầy cô xem pipeline CI chạy xanh (GitHub Actions: pytest + docker build).
2. Mở URL công khai của dịch vụ, dán link một kho GitHub, bấm Phân tích.
3. Chỉ ra biểu đồ tỷ lệ 3 nhóm, các tệp REVIEW và cột lý do.
4. Gọi /health và /analyze bằng curl; nói về khả năng mở rộng (nhiều bản container).
