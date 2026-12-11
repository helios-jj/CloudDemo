# Khai báo sử dụng công cụ AI

## Công cụ

Claude (Anthropic), dùng qua giao diện chat.

## Phần việc có dùng AI

| Phần | Việc AI hỗ trợ |
|---|---|
| `app/main.py`, `app/classifier.py` | Soạn mã nguồn bản demo (ứng dụng web và bộ phân loại) |
| `Dockerfile`, `.github/workflows/ci.yml` | Soạn cấu hình đóng gói và quy trình kiểm thử tự động |
| `tests/` | Soạn các bài kiểm thử |
| `train.py`, `DATA.md`, `README.md`, `AI_USE.md` | Soạn bản nháp tài liệu và script huấn luyện |
| `thuc_nghiem/`, `app/features.csv` | Thu thập tệp công khai, gán nhãn theo nguồn, viết script và chạy thực nghiệm |
| Báo cáo và slide | Sửa nội dung, trình bày và định dạng |

Các commit do công cụ hỗ trợ giữ nguyên dòng `Co-Authored-By` theo hướng dẫn của giảng viên.

## Cách kiểm tra lại

- Chạy `pytest -q` trên máy và trên GitHub Actions (CI phải xanh).
- Chạy thử bản demo trên Render với một kho GitHub công khai và một tệp ZIP.
- Các thành viên đọc phần mã mình đưa vào qua pull request, người khác nhận xét rồi mới merge.

## Giới hạn đã biết

Nhãn của dữ liệu thật gán tự động theo nguồn, chưa kiểm tra thủ công; macro-F1 = 0,734, chưa đạt chỉ tiêu 0,95 (xem `DATA.md`).
