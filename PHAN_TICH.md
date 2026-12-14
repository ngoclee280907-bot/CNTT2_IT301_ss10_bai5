# Phân tích bài tập hàng đợi thanh toán MoMo

## 1. Input / Output

- Input: Lựa chọn chức năng, số điện thoại, số tiền và số yêu cầu cần xử lý
- Output: Danh sách yêu cầu, mã yêu cầu mới và thông báo kết quả

Các lỗi có thể gặp:
- Số điện thoại không đủ 10 số hoặc không bắt đầu bằng 0
- Số tiền không hợp lệ
- Số lượng yêu cầu cần xử lý không phải số nguyên dương
- Hàng đợi không còn yêu cầu

## 2. Luồng chương trình

Đầu tiên chương trình tạo hàng đợi và thêm 4 yêu cầu mẫu.

Sau đó người dùng chọn chức năng trong menu:
- Chọn 1 để xem hàng đợi
- Chọn 2 để gửi yêu cầu thanh toán
- Chọn 3 để xử lý yêu cầu
- Chọn 4 để đo tốc độ và bộ nhớ
- Chọn 5 để thoát

Khi gửi yêu cầu, chương trình kiểm tra thông tin rồi thêm yêu cầu vào cuối hàng đợi. Khi xử lý, chương trình lấy yêu cầu ở đầu hàng đợi bằng popleft().

## 3. Độ phức tạp và kết quả đo

| Cách thực hiện | Lấy một phần tử | Lấy hết n phần tử |
|---|---|---|
| list.pop(0) | O(n) | O(n²) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft() | O(1) | O(n) |

Phiên bản Python: 3.13.13
Kết quả đo trên máy:

| Số phần tử | list (ms) | LinkedQueue (ms) | deque (ms) |
|---|---:|---:|---:|
| 20.000 | 22.28 | 1.25 | 0.29 |
| 40.000 | 123.47 | 2.27 | 0.47 |
| 80.000 | 361.22 | 4.79 | 0.97 |

Nhận xét: Khi số phần tử tăng, list.pop(0) chạy chậm hơn khá nhiều. LinkedQueue và deque nhanh hơn, trong đó deque có thời gian xử lý thấp nhất

## 4. Bộ nhớ

Kết quả đo với 80.000 phần tử:

| Cấu trúc | Bộ nhớ (byte) |
|---|---:|
| list | 640.056 |
| deque | 660.760 |

Deque sử dụng bộ nhớ nhiều hơn list một chút trong lần đo này. Đây là dung lượng của cấu trúc dữ liệu, chưa tính các phần tử bên trong

## 5. Kết luận

Qua bài này em hiểu hơn về hàng đợi FIFO. Qua kết quả thử nghiệm, em thấy deque phù hợp nhất vì xử lý nhanh và dễ sử dụng