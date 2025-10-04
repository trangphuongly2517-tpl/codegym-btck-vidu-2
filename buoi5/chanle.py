n = int(input("Nhập một số nguyên: "))
if n % 2 == 0:
    print(f"{n} là số chẵn")
else:
    print(f"{n} là số lẻ")
    n = int(input("Nhập một số nguyên: "))
#match
match n % 2:
    case 0:
        print(n, "là số chẵn")
    case 1:
        print(n, "là số lẻ")