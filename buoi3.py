order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    menu_choice = input("Nhập lựa chọn của bạn: ").strip()

    if not menu_choice.isdigit() or int(menu_choice) not in range(1, 5):
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    menu_choice = int(menu_choice)

    if menu_choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for index, order_code in enumerate(order_list, start=1):
                print(f"{index}. {order_code}")

    elif menu_choice == 2:
        new_order_code = input("Nhập mã đơn hàng mới: ")
        new_order_code = new_order_code.strip().upper()

        order_list.append(new_order_code)

        print("Thêm đơn hàng thành công!")
        print("Danh sách hiện tại:", order_list)

    elif menu_choice == 3:
        delete_order_code = input("Nhập mã đơn hàng cần xóa: ")
        delete_order_code = delete_order_code.strip().upper()

        if delete_order_code in order_list:
            order_list.remove(delete_order_code)
            print("Xóa đơn hàng thành công!")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    elif menu_choice == 4:
        print("Thoát chương trình.")
        break 