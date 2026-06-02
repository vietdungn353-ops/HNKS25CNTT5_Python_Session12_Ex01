cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    choice = input("""
            SHOPEE CART MANAGEMENT SYSTEM

            1. Xem chi tiêt giỏ hàng & Tính tổng tiên
            2. Thêm sản phẩm mới / Cộng dôn sô lượng
            3. Cập nhật sô lượng của một sản phẩm
            4. Xóa sản phẩm khỏi giỏ hàng
            5. Thoát chương trình

            Mời bạn chọn chức năng (1-5): """)
    if choice.isdigit():
        choice = int(choice)
        match choice:
            case 1:
                total_money = 0
                total_quantity = 0
                print("---- CHI TIẾT GIỎ HÀNG ----")
                print("STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiền")
                for index, item in enumerate(cart_items, start=1):
                    print(f"{index} | {item['id']} | {item['name']} | {item['number']} | {item['price']} | {item['number']*item['price']}")
                    total_quantity += item['number']
                    total_money += item['number']*item['price']
                print(f"Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                print(f"Tổng tiền thanh toán: {total_money:,}đ")

            case 2: 
                found = True
                id_product = input("Hãy nhập mã sản phẩm: ")
                for item in cart_items:
                    if item['id'] == id_product:
                        while True:
                            quantity_product = input("Mời bạn nhập số lượng muốn thêm: ")
                            if quantity_product.isdigit():
                                quantity_product = int(quantity_product)
                                item['number'] += quantity_product
                                found = False
                                break
                            else:
                                print("Số lượng không hợp lệ")
                        break
                if found:  
                    name_product = input("Hãy nhập tên sản phẩm: ")

                    while True:
                        quantity_product = input("Hãy nhập số lượng sản phẩm: ")
                        if quantity_product.isdigit():
                            quantity_product = int(quantity_product)
                            break
                        else:
                            print("Số lượng không hợp lệ")
                    
                    while True:
                        price_product = input("Hãy nhập số lượng sản phẩm: ")
                        if price_product.isdigit():
                            price_product = int(price_product)
                            print("Thực hiện thành công")
                            break
                        else:
                            print("Số lượng không hợp lệ")

                    new_product = {
                        "id": id_product, 
                        "name": name_product, 
                        "number": quantity_product, 
                        "price": price_product
                        }
                    cart_items.append(new_product)
                
            case 3:
                flag = True
                id_product = input("Hãy nhập mã sản phẩm: ")
                for item in cart_items:
                    if item['id'] == id_product:
                        while True:
                            quantity_product = input("Hãy nhập số lượng sản phẩm mới: ")
                            if quantity_product.isdigit():
                                quantity_product = int(quantity_product)
                                item['number'] = quantity_product
                                print("Cập nhật thành công")
                                flag = False
                                break
                            else:
                                print("Dữ liệu không hợp lệ")
                        break
                if flag:
                    print("Sản phẩm không tồn tại trong giỏ hàng.")
            
            case 4:
                check = True
                id_product = input("Hãy nhập mã sản phẩm: ")
                for item in cart_items:
                    if item['id'] == id_product:
                        cart_items.remove(item)
                        print("Xóa thành công")
                        check = False
                        break
                if check:
                    print("Sản phẩm không tồn tại trong giỏ hàng.")

            case 5:
                print("Kết thúc chương trình")
                break
            case _:
                print("Hãy nhập lựa chọn từ (1-5): ")
    else:
        print("Bạn hãy nhập số nguyên")