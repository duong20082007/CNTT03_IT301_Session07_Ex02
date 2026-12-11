"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def show_hall_menu(hall):
    """Chức năng 1: vẽ sơ đồ ghế và in dòng thống kê ghế trống."""
    print(render(hall))
    empty_seats, total_seats = free_count(hall)
    print(f"Còn trống {empty_seats}/{total_seats} ghế")


def book_menu(hall):
    """Chức năng 2: đọc tên ghế và thực hiện đặt ghế."""
    seat_text = input("Ghế (ví dụ C5): ")
    try:
        seat_name = book(hall, seat_text)
        print(f"Đã đặt ghế {seat_name}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def cancel_menu(hall):
    """Chức năng 3: đọc tên ghế và thực hiện hủy đặt ghế."""
    seat_text = input("Ghế (ví dụ C5): ")
    try:
        seat_name = cancel(hall, seat_text)
        print(f"Đã hủy ghế {seat_name}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def find_block_menu(hall):
    """Chức năng 4: đọc số người k (1-10) và gợi ý dãy ghế trống liền nhau đầu tiên."""
    raw_k = input("Số người: ").strip()
    if not raw_k.isdigit() or not (1 <= int(raw_k) <= 10):
        print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
        return

    k = int(raw_k)
    block = find_block(hall, k)
    if block is not None:
        print(f"Gợi ý: {block[0]} đến {block[1]}")
    else:
        print("Không còn đủ ghế liền nhau.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_hall_menu(hall)
        elif choice == "2":
            book_menu(hall)
        elif choice == "3":
            cancel_menu(hall)
        elif choice == "4":
            find_block_menu(hall)
        elif choice == "5":
            print("Chúc quý khách xem phim vui vẻ!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()