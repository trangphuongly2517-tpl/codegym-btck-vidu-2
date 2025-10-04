km = float(input("Nhập số km đi được: "))
tien = 0

if km <= 1:
    tien = 20000
elif km <= 5:
    tien = 20000 + (km - 1) * 15000
elif km <= 10:
    tien = 20000 + 4 * 15000 + (km - 5) * 13000
else:
    tien = 20000 + 4 * 15000 + 5 * 13000 + (km - 10) * 10000

if tien > 200000:
    tien = tien * 0.9   

print("Số km đã đi:", km)
print("Tiền taxi phải trả:", format(int(tien), ",") , "VNĐ")