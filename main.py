"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "1":
                print(f"Đang đọc: {reader.current}")
            elif choice == "2":
                print(f"Đang đọc: {visit(reader, input('Mã bài: '))}")
            elif choice == "3":
                print(f"Đang đọc: {go_back(reader)}")
            elif choice == "4":
                print(f"Đang đọc: {go_forward(reader)}")
            elif choice == "5":
                print("1. Lịch sử quay lại")
                print("2. Lịch sử tiến tới")
                selection = input("Chọn lịch sử (1-2): ").strip()
                if selection in ("1", "2"):
                    which = "back" if selection == "1" else "forward"
                    print(", ".join(history(reader, which)) or "(trống)")
                else:
                    print("Lựa chọn không hợp lệ.")
            elif choice == "6":
                print("Cảm ơn bạn đã đọc VnExpress!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
