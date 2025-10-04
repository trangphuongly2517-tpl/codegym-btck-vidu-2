month = int(input("Nhập tháng (1-12): "))
year = int(input("Nhập năm: "))
match month:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        print(f"Tháng {month} có 31 ngày.")
    case 4 | 6 | 9 | 11:
        print(f"Tháng {month} có 30 ngày.")
    case 2:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print("Tháng 2 có 29 ngày (năm nhuận).")
        else:
            print("Tháng 2 có 28 ngày.")
    case _:
        print("Tháng không hợp lệ! Vui lòng nhập từ 1 đến 12.")