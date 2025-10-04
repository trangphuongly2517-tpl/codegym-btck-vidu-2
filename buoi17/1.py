# Tạo giỏ hàng trống
cart = []

while True:
    print("\n===== MENU GIỎ HÀNG =====")
    print("1. Thêm sản phẩm")
    print("2. Xoá sản phẩm")
    print("3. Xem giỏ hàng")
    print("4. Thoát")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        product = input("Nhập tên sản phẩm cần thêm: ")
        cart.append(product)
        print(f"✅ Đã thêm '{product}' vào giỏ hàng.")

    elif choice == "2":
        product = input("Nhập tên sản phẩm cần xoá: ")
        try:
            cart.remove(product)
            print(f"🗑️ Đã xoá '{product}' khỏi giỏ hàng.")
        except ValueError:
            print(f"⚠️ Sản phẩm '{product}' không có trong giỏ.")

    elif choice == "3":
        if cart:
            print("🛒 Giỏ hàng hiện tại:", cart)
        else:
            print("🛒 Giỏ hàng đang trống.")

    elif choice == "4":
        print("🚪 Thoát chương trình...")
        break

    else:
        print("⚠️ Lựa chọn không hợp lệ, vui lòng chọn 1-4.")

print(f"\nTổng số sản phẩm trong giỏ: {len(cart)}")
