product_laptop = 0
product_phone = 0
product_table = 0


while True:
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5.Thoát chương trình")
    choice= int(input("Nhập lựa chọn của bạn: "))
    match choice:
        case 5:
            print("Lỗi!!!")
        case 0:
            print("Bạn đã thoát chương trình!!!")
            break
        case 1:
            print("=== HỆ THỐNG QUẢN LÝ KHO ===")
            print(f"Số lượng hiện tại của máy tính: {product_laptop}")
            for i in range (product_laptop):
                print("*", end=" ")
            print(f"Số lương hiện tại của điện thoại: {product_phone}")
            for i in range (product_phone):
                print("*", end=" ")
            print(f"Số lượng hiện tại của máy tính bảng : {product_table}")
            for i in range (product_table):
                print("*", end=" ")
        case 4:
            if product_laptop < 10:
                print("CẢNH BÁO! Mặt hàng sắp hết")
            elif product_phone < 10:
                print("CẢNH BÁO! Mặt hàng sắp hết")
            elif product_table < 10:
                print("CẢNH BÁO! Mặt hàng sắp hết")
        case 2:
            add_product = input("Nhập hàng muốn nhập kho (1-Laptop, 2-Phone, 3-Tablet)")
            
