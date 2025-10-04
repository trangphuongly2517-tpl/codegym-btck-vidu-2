def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Lỗi: Không thể chia cho 0"
print("Chọn phép toán:")
print("1. Cộng")
print("2. Trừ")
print("3. Nhân")
print("4. Chia")
choice = input("Nhập lựa chọn (1/2/3/4): ")
num1 = float(input("Nhập số thứ nhất: "))
num2 = float(input("Nhập số thứ hai: "))
if choice == "1":
    print(f"Kết quả: {num1} + {num2} = {add(num1, num2)}")
elif choice == "2":
    print(f"Kết quả: {num1} - {num2} = {subtract(num1, num2)}")
elif choice == "3":
    print(f"Kết quả: {num1} * {num2} = {multiply(num1, num2)}")
elif choice == "4":
    print(f"Kết quả: {num1} / {num2} = {divide(num1, num2)}")
else:
    print("Lựa chọn không hợp lệ!")