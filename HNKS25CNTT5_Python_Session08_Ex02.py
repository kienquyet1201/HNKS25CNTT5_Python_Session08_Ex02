while True:
    print("-------HỆ THỐNG QUẢN LÝ THÔNG TIN SẢN PHẨM-------")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo         |")
    print("| 2. Chuẩn hóa tên shop                           |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                  |")
    print("| 4. Tìm kiếm và thay thế từ khóa                 |")
    print("| 5. Thoát chương trình                           |")
    print("--------------------------------------------------")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if choice != "1" and choice != "2" and choice != "3" and choice != "4" and choice != "5":
        print("Lựa chọn không hợp lệ !")
        continue
    if choice == "1":

        shop_name = input("Nhập tên shop: ").strip()
        if shop_name == "":
            print("Tên shop không được rỗng !")
            continue
        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ").strip()
        if product_description == "":
            print("Mô tả sản phẩm không được rỗng !")
            continue
        category = input("Nhập danh mục sản phẩm: ")
        keyword_input = input(
            "Nhập danh sách từ khóa (cách nhau dấu phẩy): "
        )

        # Tách keyword thành list
        keywords = keyword_input.split(",")
        clean_keywords = []
        for word in keywords:
            clean_keywords += [word.strip()]
        keywords = clean_keywords
        # Chuẩn hóa dữ liệu
        shop_name = shop_name.strip()
        product_name = product_name.strip().title()
        product_description = product_description.strip()
        category = category.strip().lower()
        # Thống kê
        description_length = len(product_description)
        keyword_count = len(keywords)

        # Hiển thị kết quả
        print("========= BÁO CÁO ==========")
        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm: {product_name}")
        print(f"Mô tả sản phẩm: {product_description}")
        print(f"Độ dài mô tả: {description_length}")
        print(f"Danh mục sản phẩm: {category}")
        print(f"Danh sách từ khóa: {keywords}")
        print(f"Số lượng từ khóa: {keyword_count}")
        print("Mô tả chữ thường:")
        print(product_description.lower())
        print("Mô tả chữ hoa:")
        print(product_description.upper())

    elif choice == "2":

        if shop_name == "":
            print("Chưa có dữ liệu shop !")
            continue

        print(f"Tên shop ban đầu: {shop_name}")

        normalized_shop = shop_name.strip().lower()

        normalized_shop = normalized_shop.replace(" ", "-")

        if not normalized_shop.startswith("shop-"):
            normalized_shop = f"shop-{normalized_shop}"

        print(f"Tên shop chuẩn hóa: {normalized_shop}")

    elif choice == "3":

        discount_code = input(
            "Nhập mã giảm giá cần kiểm tra: "
        ).strip()
        if discount_code == "":
            print("Mã giảm giá không được rỗng !")
        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")
        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")
        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ gồm chữ và số")
        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
        else:
            print("Mã giảm giá hợp lệ")

    elif choice == "4":
        if product_description == "":
            print("Chưa có mô tả sản phẩm !")
            continue
        keyword = input("Nhập từ khóa cần tìm: ")
        new_keyword = input("Nhập từ khóa thay thế: ")
        if keyword in product_description:
            count = product_description.count(keyword)
            product_description = product_description.replace(
                keyword,
                new_keyword
            )
            print(f"Số lần xuất hiện của từ khóa: {count}")

            print("Mô tả sau khi thay thế:")
            print(product_description)
        else:
            print("Không tìm thấy từ khóa")
    elif choice == "5":

        print("Thoát chương trình")
        break