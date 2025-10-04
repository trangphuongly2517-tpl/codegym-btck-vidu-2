# Bước 1: Nhập chiều cao của tam giác
while True:
    try:
        h = int(input("Nhập chiều cao tam giác: "))
        if h > 0:
            break
        else:
            print("Chiều cao phải là số nguyên dương!")
    except ValueError:
        print("Vui lòng nhập số nguyên hợp lệ!")

# Bước 2 & 3: Vẽ tam giác

print("\nTam giác vuông hướng lên:")
for i in range(1, h + 1):
    print("*" * i)

print("\nTam giác vuông hướng xuống:")
for i in range(h, 0, -1):
    print("*" * i)

print("\nTam giác cân hướng lên:")
for i in range(1, h + 1):
    print(" " * (h - i) + "*" * (2 * i - 1))

print("\nTam giác cân hướng xuống:")
for i in range(h, 0, -1):
    print(" " * (h - i) + "*" * (2 * i - 1))
