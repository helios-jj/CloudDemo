# Mô tả dữ liệu huấn luyện

## Nguồn dữ liệu

2.000 tệp thật từ kho mã và thư viện công khai: 700 PROJECT (15 kho), 700 VENDORED (56 thư viện npm, pip),
600 GENERATED (21 nguồn). Danh sách tệp ở `thuc_nghiem/dataset.csv`.
`app/features.csv` chỉ chứa đặc trưng, nhãn và mã nguồn gốc, không chứa mã nguồn của các tệp.

## Đặc trưng (9 giá trị cho mỗi tệp)

Số dòng; độ dài dòng trung bình; độ dài dòng lớn nhất; tỷ lệ ký tự đặc biệt; tỷ lệ chú thích;
dấu hiệu sinh tự động ở đầu tệp; thông báo giấy phép; đường dẫn thư viện ngoài; đường dẫn tệp sinh tự động.

Khi huấn luyện, đường dẫn được thay bằng đường dẫn trung tính nên hai đặc trưng đường dẫn bằng 0.
Phần đường dẫn do luật trong `classifier.py` xử lý.

## Kết quả

Macro-F1 = 0,734 (PROJECT 0,623; VENDORED 0,623; GENERATED 0,956), kiểm định chéo 5 phần tách theo nguồn.

## Hạn chế

- Nhãn gán theo nguồn gốc tệp, chưa kiểm tra thủ công.
- PROJECT là mã của dự án công khai, không phải bài làm của sinh viên.
- Phiên bản commit của các nguồn chưa được cố định.
