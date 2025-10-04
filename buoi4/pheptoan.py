a = float(input("Nhập số thứ nhất: "))
b = float(input("Nhập số thứ hai: "))
phepTinh = input("Nhập phép toán (+, -, *, /): ")

if phepTinh == "+":
    ket_qua = a + b
    print("Kết quả:", ket_qua)
elif phepTinh == "-":
    ket_qua = a - b
    print("Kết quả:", ket_qua)
elif phepTinh  == "*":
    ket_qua = a * b
    print("Kết quả:", ket_qua)
elif phepTinh == "/":
    if b != 0:
        ket_qua = a / b
        print("Kết quả:", ket_qua)
    else:
        print("Lỗi: Không thể chia cho 0")
else:
    print("Phép toán không hợp lệ")
