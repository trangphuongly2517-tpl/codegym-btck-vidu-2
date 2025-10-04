kwh = float(input("Nhập số kWh tiêu thụ: "))

if kwh <= 50:
    tien = kwh * 1678
elif kwh <= 100:
    tien = 50 * 1678 + (kwh - 50) * 1734
else:
    tien = 50 * 1678 + 50 * 1734 + (kwh - 100) * 2014

# Làm tròn và in
tien = round(tien)  
print(f"Tiền điện phải trả: {tien:.0f} đồng")
