import lenh_cho

def main():
    line = lenh_cho.make_line()

    while True:
        print("\n===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
        print("1. Xem lệnh chờ")
        print("2. Nhập lệnh")
        print("3. Xử lý lệnh")
        print("4. Đo so sánh với list")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ")

        if choice == '1':
            curr = line.head
            total_money = 0
            while curr:
                o = curr.value
                print(f"{o[0]} | {o[1]} | {lenh_cho.money(o[2])}")
                total_money += o[2]
                curr = curr.next
            print(f"Tổng: {line.size} lệnh, {lenh_cho.money(total_money)}")

        elif choice == '2':
            acc = input("Tài khoản nhận: ")
            amt = input("Số tiền: ")
            try:
                order = lenh_cho.submit(line, acc, amt)
                print(f"Đã nhập {order[0]}: {lenh_cho.money(order[2])}. Còn {line.size} lệnh chờ.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == '3':
            k_text = input("Số lệnh cần xử lý: ")
            try:
                processed = lenh_cho.process(line, k_text)
                for o in processed:
                    print(f"Đã xử lý {o[0]}: {lenh_cho.money(o[2])}")
                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == '4':
            results = lenh_cho.bench_drain((10000, 20000, 40000))
            print("n | pop(0) (ms) | remove_first (ms)")
            for r in results:
                print(f"{r[0]} | {r[1]:.1f} | {r[2]:.1f}")
            slot, node = lenh_cho.memory_per_item()
            print(f"Bộ nhớ mỗi phần tử: list {slot:.0f} byte, node {node} byte")

        elif choice == '5':
            print("Agribank cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
