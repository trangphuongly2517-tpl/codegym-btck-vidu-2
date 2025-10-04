# Nhập số lượng phần tử cần in
n = int(input("Nhập số lượng số Fibonacci cần in: "))

a, b = 0, 1   # hai số đầu tiên
count = 0

print("Dãy Fibonacci:")
while count < n:
    print(a, end=" ")
    a, b = b, a + b   # cập nhật 2 số tiếp theo
    count += 1
