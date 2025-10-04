so_du = 5000000  

# Nhập số tiền muốn rút
rut_tien = int(input("Nhập số tiền muốn rút: "))

# Kiểm tra điều kiện
if rut_tien % 50000 == 0:   
    if rut_tien <= so_du:  
        so_du -= rut_tien
        print("Rút tiền thành công!")
        print("Số dư còn lại:", so_du, "VNĐ")
    else:
        print("Số tiền rút vượt quá số dư!")
else:
    print("Số tiền phải là bội số của 50,000!")