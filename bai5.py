product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("hãy nhập vào lựa chọn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("danh sách rỗng!")
            continue

        else:
            print("danh sách sản phẩm hiện tại:")

            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "hết hàng"
                elif product["quantity"] <= 5:
                    status = "sắp hết hàng"
                else:
                    status = "còn hàng"

                print(
                f"{i + 1}. Mã SP: {product['product_id']} | "
                f"Tên: {product['product_name']} | "
                f"Giá: {product['price']} | "
                f"Tồn kho: {product['quantity']} | "
                f"Đã bán: {product['sold']} | "
                f"Đổi trả: {product['returned']} | "
                f"Giảm giá: {product['discount']}% | "
                f"Trạng thái: {status}"
                )

    elif choice == "2":
        code_product = input("hãy nhập vào mã: ").strip().upper()
        amount_product = input("hãy nhập vào số lượng muốn mua:").strip()

        if amount_product.isdigit() or int(amount_product) <= 0:
            print("phải là số nguyên dương")

        else:
            amount_product = int(amount_product)

            found = False

            for product in product_list:
                if product_list["product_id"] == code_product:
                    found =True
                    
                    if amount_product > product_list["quantity"]:
                        print("số lượng muốn mua không được quá tồn kho")

                    else:
                        after_discount = product_list["price"] * (100 - product_list["discount"]) / 100

                        total = after_discount * amount_product

                        product_list["quantity"] -= amount_product
                        product_list["sold"] += amount_product

                        print("bán hàng thành công")
                        print("tổng tiền cần thanh toán là:", total, "VNĐ")

                        break
        if not found:
            print("mã sản phẩm ko tìm thấy")

    elif choice == "3":
        return_product = input("hay nhập vào mã muốn trả:").strip().upper()
        return_amount = input("nhập số lượng muốn trả:").strip()

        if return_amount.isdigit() or int(return_amount) <= 0:
            print("phải là số nguyên dương")

        else:
            return_amount = int(return_amount)

            found = False

            for i in range(len(product_list)):
                if product_list["product_id"] == return_product:
                    found = True
                    
                    if return_amount > product_list["sold"]:
                        print("không được lớn hơn số lượng đã bán")

                    else:
                        after_discount = product["price"] * (100 - product["discount"]) / 100

                        refund = after_discount * return_amount

                        product_list["sold"] -= return_amount
                        product_list["quantity"] += return_amount
                        product_list["returned"] += return_amount

                        print("số tiền hoàn lại là:", refund)
                        break

                    if not found:
                        print("không tìm thấy mã")
                        break

    elif choice == "4":
        discount_product = input("hãy nhập mã cần giảm giá: ").strip().upper()
        discount_percent = input("hãy nhập phần trăm giảm giá").strip()

        if not discount_percent.isdigit():
            print("Phần trăm giảm giá phải là số nguyên.")

        else:
            discount_percent = int(discount_percent)

            if discount_percent < 0 or discount_percent > 70:
                print("Phần trăm giảm giá phải từ 0 đến 70.")

            else:
                found = False

                for i in range(len(product_list)):
                    if product_list[i]["product_id"] == discount_product:
                        found = True
                        product_list[i]["discount"] = discount_percent

                        print("Cập nhật giảm giá thành công.")
                        print("Mức giảm giá mới:", discount_percent, "%")
                        break


                    
            if not found:
                print("không tìm thấy mã")

    elif choice == "5":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        quantity = input("Nhập số lượng nhập thêm: ").strip()

        if not quantity.isdigit() or int(quantity) <= 0:
            print("Số lượng nhập thêm phải là số nguyên dương.")
        else:
            quantity = int(quantity)

            found = False

            for i in range(len(product_list)):
                if product_list[i]["product_id"] == product_id:
                    found = True

                    product_list[i]["stock"] += quantity

                    print("Nhập hàng thành công.")
                    print("Tồn kho hiện tại:", product_list[i]["stock"])
                    break

            if not found:
                print("Không tìm thấy sản phẩm.")

    elif choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print("lựa chọn không hợp lệ! phải chọn từ 1-6")
        break












