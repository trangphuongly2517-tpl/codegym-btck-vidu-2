def sum_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

while True:
    try:
        n = int(input("Nhập một số nguyên dương: "))
        if n > 0:
            break
        else:
            print("Vui lòng nhập một số nguyên dương lớn hơn 0.")
    except ValueError:
        print("Vui lòng nhập một số hợp lệ.")

# Tính kết quả sau khi có n hợp lệ
result = sum_numbers(n)
print(f"Tổng các số từ 1 đến {n} là: {result}")
