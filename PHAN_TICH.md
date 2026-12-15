
# PHÂN TÍCH BÀI TẬP HÀNG ĐỢI THANH TOÁN MOMO

## 1. Input / Output

| Trường hợp | Input | Output |
|---|---|---|
| Xem hàng đợi | Chọn 1 | Hiển thị danh sách yêu cầu |
| Gửi yêu cầu đúng | SĐT 0977123456, tiền 300000 | Tạo mã YC00005 |
| Sai số điện thoại | SĐT 977123456 | Báo lỗi số điện thoại |
| Sai số tiền | Tiền 999 hoặc 50000001 | Báo lỗi số tiền |
| Xử lý yêu cầu | Chọn 3, nhập 2 | Xử lý 2 yêu cầu đầu tiên |
| Số lượng không hợp lệ | Nhập 0 hoặc abc | Báo lỗi |
| Hàng đợi rỗng | Xử lý khi không còn yêu cầu | Báo không có yêu cầu |
| Sai lựa chọn | Nhập x | Báo lựa chọn không hợp lệ |

## 2. Luồng chương trình

Chương trình tạo hàng đợi và thêm 4 yêu cầu mẫu. Người dùng chọn chức năng trong menu để xem, gửi hoặc xử lý yêu cầu, đo hiệu năng và thoát.

Khi gửi, chương trình kiểm tra thông tin rồi thêm yêu cầu vào cuối hàng đợi bằng append(). Khi xử lý, chương trình dùng popleft() để lấy yêu cầu đầu tiên, đảm bảo nguyên tắc FIFO.

## 3. Độ phức tạp và kết quả đo

| Cách thực hiện | Lấy 1 phần tử | Lấy hết n phần tử |
|---|---|---|
| list.pop(0) | O(n) | O(n²) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft() | O(1) | O(n) |

Phiên bản Python: 3.13.13.

Kết quả đo trên máy:

| Số phần tử | list (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | 34,8 | 1,6 | 0,3 |
| 40.000 | 91,6 | 2,1 | 0,4 |
| 80.000 | 353,7 | 4,2 | 0,9 |

Hệ số tăng thời gian khi số phần tử tăng gấp đôi:

| Cấu trúc | 20k → 40k | 40k → 80k |
|---|---:|---:|
| list | 2,63 lần | 3,86 lần |
| LinkedQueue | 1,31 lần | 2 lần |
| deque | 1,33 lần | 2,25 lần |

Nhận xét: list.pop(0) chậm hơn rõ rệt khi số phần tử tăng. LinkedQueue và deque có thời gian tăng gần tuyến tính.

## 4. Bộ nhớ và so sánh

Kết quả đo với 80.000 phần tử:

| Cấu trúc | Bộ nhớ |
|---|---:|
| list | 640056 byte |
| deque | 660760 byte |

Ưu, nhược điểm:

- LinkedQueue: Giúp hiểu cách xây dựng hàng đợi bằng Node, nhưng phải tự quản lý các nút và con trỏ.
- deque: Dễ sử dụng, tốc độ nhanh, nhưng phụ thuộc vào thư viện có sẵn của Python.

Số liệu bộ nhớ trên là dung lượng cấu trúc dữ liệu, chưa tính riêng bộ nhớ các phần tử bên trong.

## 5. Kết luận

Qua bài này em hiểu hơn về hàng đợi FIFO. Qua kết quả thử nghiệm, em thấy deque phù hợp nhất vì xử lý nhanh và dễ sử dụng