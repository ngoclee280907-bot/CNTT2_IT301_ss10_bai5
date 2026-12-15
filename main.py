"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""

from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    queue = make_queue()
    first = True

    while True:
        if not first:
            print()
        show_menu()
        first = False

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                if not queue.requests:
                    print("Không có yêu cầu đang chờ")
                else:
                    for code, phone, amount in queue.requests:
                        print(f"{code} | {phone} | {money(amount)}")
                    print(f"Đang chờ: {len(queue.requests)} yêu cầu")

            elif choice == "2":
                phone = input("Số điện thoại: ")
                amount = input("Số tiền: ")
                request = submit(queue, phone, amount)
                print(f"Đã nhận {request[0]}: {money(request[2])}.")

            elif choice == "3":
                k = input("Số yêu cầu cần xử lý: ")
                requests = process(queue, k)
                for code, phone, amount in requests:
                    print(f"Đã xử lý {code}: {money(amount)}")

            elif choice == "4":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, list_ms, linked_ms, deque_ms in bench_drain(SIZES):
                    print(f"{n} | {list_ms:.1f} | {linked_ms:.1f} | {deque_ms:.1f}")

                list_memory, deque_memory = memory_report(80000)
                print(f"80000 phần tử: list {list_memory} byte, deque {deque_memory} byte")

            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
