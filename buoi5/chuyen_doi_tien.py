so_tien = float(input("Nhập số tiền muốn quy đổi: "))
don_vi = input("Nhập đơn vị tiền tệ (USD/EUR/JPY): ").upper()

# Bước 4: Thực hiện chuyển đổi
match don_vi:
    case "USD":
        ty_gia = 24000
    case "EUR":
        ty_gia = 26000
    case _:
        print("Đơn vị tiền tệ không hợp lệ!")
        ty_gia = None

if ty_gia:
    ket_qua = so_tien * ty_gia
    print(f"{so_tien} {don_vi} = {ket_qua:,.0f} VND")
