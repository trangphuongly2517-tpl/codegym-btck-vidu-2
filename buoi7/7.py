n = int(input("Nhập số lượng số chẵn cần in: "))

print(f"{n} số chẵn đầu tiên là:")
for i in range(1, n + 1):
    print(i * 2, end=" ")
