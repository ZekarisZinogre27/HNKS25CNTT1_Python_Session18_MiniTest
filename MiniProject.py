orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

def main_menu():
    while True:
        try:
            print("==========================================")
            print("      QUẢN LÝ ĐƠN HÀNG - AGENT ORDER      ")
            print("==========================================")
            print("1. Xem danh sách đơn hàng hiện có         ")
            print("2. Tạo mới đơn hàng đại lý                ")
            print("3. Cập nhật trạng thái thanh toán         ")
            print("4. Tính tổng doanh thu & Chiết khâu       ")
            print("5. Thoát chương trình                     ")
            print("==========================================")
            choice = input("Chọn chức năng mà bạn muốn dùng: ")
            choice = int(choice)
        except ValueError:
            print("Lỗi nhập sai kiểu dữ liệu")
        if choice == 1:
            Choice1(orders)
        elif choice == 2:
            print("")
        elif choice == 3:
            print("")
        elif choice == 4:
            print("")
        elif choice == 5:
            print("Thoát chương trình. Tạm biệt.")
            break
        else:
            print("Lựa chọn sai chức năng. Vui lòng nhập lại chức năng (Từ 1-5): ")

def Choice1(item):
    print()



main_menu()