"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    for i, (code, name, qty) in enumerate(shelf.items(), 1):
        print(f"{i}. {code} | {name} | {qty} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")


def main():
    shelf = make_shelf()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_shelf(shelf)
            elif choice == "2":
                code = input("Mã thuốc: ")
                name = input("Tên thuốc: ")
                qty = input("Số hộp: ")
                action, drug = receive(shelf, code, name, qty)
                prefix = "Đã cộng thêm" if action == "cộng" else "Đã thêm mới"
                print(f"{prefix} {drug[0]}: còn {drug[2]} hộp.")
            elif choice == "3":
                code = input("Mã thuốc: ")
                before = shelf.checks
                i = shelf.find(code)
                count = shelf.checks - before
                if i is None:
                    print(f"Không có thuốc này (so sánh {count} mã).")
                else:
                    drug = shelf.get(i)
                    print(f"Vị trí {i + 1}: {drug[1]}, còn {drug[2]} hộp (so sánh {count} mã).")
            elif choice == "4":
                code = input("Mã thuốc: ")
                qty = input("Số hộp: ")
                drug = sell(shelf, code, qty)
                print(f"Đã bán {drug[0]}: còn {drug[2]} hộp.")
            elif choice == "5":
                print("Đã đóng quầy. Chúc sức khỏe!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nĐã đóng quầy. Chúc sức khỏe!")
            break


if __name__ == "__main__":
    main()
