"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart. Chạy: python main.py"""
from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()
    while True:
        show_menu()
        choice = input("Chọn: ").strip()
        try:
            if choice == "1":
                print("Quầy 1:", store.lanes[0].to_text())
                print("Quầy 2:", store.lanes[1].to_text())
            elif choice == "2":
                lane_text = input("Chọn quầy (1/2): ").strip()
                number = join(store, lane_text)
                print(f"Khách {number} đã vào quầy {lane_text.strip()}.")
            elif choice == "3":
                moved = merge_v1(store.lanes[0], store.lanes[1])
                print(f"Đã đóng quầy 2, chuyển {moved} khách sang quầy 1.")
            elif choice == "4":
                lane_text = input("Chọn quầy (1/2): ").strip()
                number = serve(store, lane_text)
                print(f"Đã phục vụ khách {number}.")
            elif choice == "5":
                print("n | Giải pháp 1 (ms) | Giải pháp 2 (ms)")
                for n, ms1, ms2 in benchmark(SIZES):
                    print(f"{n} | {ms1:.3f} | {ms2:.3f}")
            elif choice == "6":
                print("Cảm ơn bạn đã sử dụng quầy thu ngân Co.opmart!")
                break
            else:
                print("Lựa chọn không hợp lệ.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
