# Mô tả dữ liệu huấn luyện

## Nguồn dữ liệu

Bộ dữ liệu trong bản demo là **dữ liệu mô phỏng**, do hàm `train()` trong `app/classifier.py` sinh ra
bằng bộ sinh số ngẫu nhiên có hạt giống cố định (`seed=7`), nên chạy lại cho kết quả giống nhau.
Nhóm chưa dùng kho mã thật có gán nhãn tay. Lý do: bản demo cần chạy được ngay trên môi trường đám mây
mà không phụ thuộc tệp dữ liệu bên ngoài.

## Nhãn

| Nhãn | Ý nghĩa | Số mẫu |
|---|---|---|
| PROJECT | Mã do sinh viên tự viết | 600 |
| VENDORED | Thư viện bên thứ ba chép vào kho | 600 |
| GENERATED | Tệp sinh tự động (protobuf, bản build, tệp khóa) | 600 |

Tổng cộng 1.800 mẫu. Nhãn REVIEW không có trong dữ liệu huấn luyện: đây là nhãn đầu ra khi luật và mô hình
mâu thuẫn hoặc mô hình không đủ tin cậy (dưới 0,6).

## Đặc trưng (9 giá trị cho mỗi tệp)

1. Số dòng
2. Độ dài dòng trung bình
3. Độ dài dòng lớn nhất
4. Tỷ lệ ký tự không phải chữ hoặc số
5. Tỷ lệ dòng chú thích
6. Đầu tệp có dấu hiệu sinh tự động (0/1)
7. Đầu tệp có thông báo giấy phép (0/1)
8. Đường dẫn nằm trong thư mục thư viện ngoài như `node_modules`, `vendor` (0/1)
9. Đường dẫn khớp mẫu tệp sinh tự động như `dist/`, `*.min.js`, `*_pb2.py` (0/1)

Đặc trưng 6 và 7 chỉ xét các dòng chú thích trong 15 dòng đầu, để không khớp nhầm chuỗi nằm trong code.

## Hạn chế

- Giá trị của từng nhãn được chọn theo hiểu biết về hình dạng của từng loại tệp, chưa đo từ kho mã thật.
- Vì vậy độ chính xác in ra bởi `train.py` là độ chính xác trên dữ liệu mô phỏng, **không** dùng làm kết quả thực nghiệm của đề tài.
- Hướng phát triển: gán nhãn tay một tập kho mã thật, thay phần sinh dữ liệu mô phỏng bằng đọc tập đó.
