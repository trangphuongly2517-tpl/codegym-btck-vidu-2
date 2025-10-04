# Dữ liệu ban đầu
inventory = {
    "Tao": 0,
    "Chuoi": 100,
    "Cam": 75
}

def hien_thi_kho():
    print("\n--- DANH SÁCH KHO HÀNG ---")
    for sp, sl in inventory.items():
        print(f"{sp}: {sl}")
    print("--------------------------")

def ban_san_pham(ten_sp, so_luong):
    if ten_sp in inventory:
        if inventory[ten_sp] >= so_luong:
            inventory[ten_sp] -= so_luong
            print(f"Đã bán {so_luong} {ten_sp}. Còn lại: {inventory[ten_sp]}")
        else:
            print("Không đủ hàng để bán!")
    else:
        print("Sản phẩm không tồn tại trong kho!")

def them_san_pham(ten_sp, so_luong):
    if ten_sp in inventory:
        inventory[ten_sp] += so_luong
        print(f"Đã cập nhật {ten_sp}, số lượng mới: {inventory[ten_sp]}")
    else:
        inventory[ten_sp] = so_luong
        print(f"Đã thêm sản phẩm {ten_sp} với số lượng {so_luong}")

def xoa_het_hang():
    het_hang = [sp for sp, sl in inventory.items() if sl == 0]
    for sp in het_hang:
        del inventory[sp]
        print(f"Đã xóa sản phẩm {sp} vì hết hàng.")

def tim_nhieu_nhat():
    if inventory:
        sp_max = max(inventory, key=inventory.get)
        print(f"Sản phẩm nhiều hàng nhất: {sp_max} ({inventory[sp_max]})")
    else:
        print("Kho đang trống!")

# -------------------
hien_thi_kho()
ban_san_pham("Chuoi", 20)
them_san_pham("Xoai", 50)
xoa_het_hang()
hien_thi_kho()
tim_nhieu_nhat()
