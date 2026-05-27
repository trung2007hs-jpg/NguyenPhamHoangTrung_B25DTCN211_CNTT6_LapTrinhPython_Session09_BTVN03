# - I: 
#   + Lựa chọn menu choice: Chuỗi ký tự (String).
#   + Mã đơn hàng nhập vào new_order`, `delete_order: Chuỗi ký tự (String).
# - O: 
#   + Danh sách đơn hàng được định dạng STT rõ ràng hoặc thông báo trống.
#   + Các thông báo phản hồi trạng thái thành công hoặc báo lỗi hệ thống.
# - Giải pháp:
#   + Dữ liệu: Dùng một List đơn giản `order_list` lưu trữ các chuỗi mã đơn hàng.
#   + Chuẩn hóa: Sử dụng kết hợp .strip().upper() để xóa khoảng trắng và viết hoa mã đơn hàng.
#   + Menu: while True kết hợp match-case. Trường hợp mặc định case _ sẽ bắt toàn bộ lỗi nhập sai menu.
#   + Case 1: Dùng if not order_list check rỗng. Nếu có dữ liệu, dùng enumerate(..., 1) để in ra dạng danh sách có STT.
#   + Case 2: Nhập -> Chuẩn hóa -> Dùng phương thức `.append()` để thêm vào cuối mảng.
#   + C3: Nhập -> Chuẩn hóa -> Dùng in để kiểm tra tồn tại. Nếu có thì dùng .remove(), nếu không có thì báo lỗi cụ thể.
#   + C4: In thông báo và gọi lệnh `break` kết thúc vòng lặp.

order_list = ["GE001", "GE002", "GE003"]

while True:
    # Hiển thị Menu hệ thống
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("=" * 50)
    
    choice = input("Mời bạn chọn chức năng (1-4): ").strip()
    
    match choice:
        case '1':
            print("\n--- DANH SÁCH ĐƠN HÀNG ---")
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, 1):
                    print(f"{index}. {order}")
                    
        case '2':
            print("\n--- THÊM ĐƠN HÀNG MỚI ---")
            raw_input = input("Nhập mã đơn hàng mới: ")
            
            new_order = raw_input.strip().upper()
            
            if new_order == "":
                print("Lỗi: Mã đơn hàng không được để trống!")
                continue
                
            order_list.append(new_order)
            print(f"-> Thêm mới đơn hàng {new_order} thành công!")
            
        case '3':
            print("\n--- XÓA ĐƠN HÀNG THEO MÃ ---")
            raw_input = input("Nhập mã đơn hàng cần xóa: ")
            
            delete_order = raw_input.strip().upper()
            if delete_order in order_list:
                order_list.remove(delete_order)
                print(f"-> Đã xóa đơn hàng {delete_order} thành công khỏi hệ thống!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")     
        case '4':
            print("\nThoát chương trình. Tạm biệt!")
            break 
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")