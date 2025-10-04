scores = [
    [8, 7, 9],
    [6, 9, 10],
    [7, 8, 6]
]
total_toan = 0
total_ly = 0
total_hoa = 0
for i, diem_hv in enumerate(scores, start=1):
    diem_toan, diem_ly, diem_hoa = diem_hv

    tong_diem = diem_toan + diem_ly + diem_hoa
    print(f"Học viên  {i} total: {tong_diem}")

    total_toan += diem_toan
    total_ly += diem_ly
    total_hoa += diem_hoa

print()
print("Toán total:", total_toan)
print("Lý total:", total_ly)
print("Hóa total:", total_hoa)
