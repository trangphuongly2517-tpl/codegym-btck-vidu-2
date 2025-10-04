a = float(input("Nhập a: "))
b = float(input("Nhập b: "))

if a != 0:
    x = round(-b / a, 3)   
    print(f"Phương trình có nghiệm duy nhất: x = {x}")
elif a == 0 and b == 0:
    print("Phương trình có vô số nghiệm")
else:
    print("Phương trình vô nghiệm")