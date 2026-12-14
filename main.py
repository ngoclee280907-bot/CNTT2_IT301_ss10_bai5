"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        try:
            if choice == "1":
                if not queue.requests:
                    print("Không có yêu cầu đang chờ")
                else:
                    for code, phone, amount in queue.requests:
                        print(f"{code} | {phone} | {money(amount)}")
                    print(f"Đang chờ: {len(queue.requests)} yêu cầu")

            elif choice == "2":
                phone = input("Nhập số điện thoại: ")
                amount = input("Nhập số tiền: ")
                request = submit(queue, phone, amount)
                print(f"Đã nhận {request[0]}: {money(request[2])}.")

            elif choice == "3":
                k = input("Nhập số yêu cầu cần xử lý: ")
                requests = process(queue, k)
                for code, phone, amount in requests:
                    print(f"Đã xử lý {code}: {money(amount)}")

            elif choice == "4":
                print("Đang đo tốc độ xử lý...")
                for n, list_ms, linked_ms, deque_ms in bench_drain(SIZES):
                    print(f"{n}: list={list_ms:.2f} ms | LinkedQueue={linked_ms:.2f} ms | deque={deque_ms:.2f} ms")
                list_memory, deque_memory = memory_report(80000)
                print(f"Bộ nhớ list: {list_memory} bytes")
                print(f"Bộ nhớ deque: {deque_memory} bytes")
                
            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")

if __name__ == "__main__":
    main()
