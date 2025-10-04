def is_leap_year(year):
    """Hàm kiểm tra năm nhuận"""
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

while True:
    try:
        year = int(input("Nhập một năm (số nguyên dương): "))
        if year > 0:
            break
        else:
            print("Năm phải lớn hơn 0. Vui lòng nhập lại.")
    except ValueError:
        print("Giá trị không hợp lệ! Vui lòng nhập số nguyên.")

if is_leap_year(year):
    print(f"{year} là năm nhuận.")
else:
    print(f"{year} không phải là năm nhuận.")
