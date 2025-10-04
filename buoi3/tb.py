m1 = float(input("Nhập điểm môn 1: "))
m2 = float(input("Nhập điểm môn 2: "))
m3 = float(input("Nhập điểm môn 3: "))

avg = (m1 + m2 + m3) / 3

if avg >= 8:
 result = "Giỏi"
elif avg >= 6.5:
 result = "Khá"
elif avg >= 5:
 result = "Trung bình"
else:
 result = "Yếu"

print("Điểm trung bình:", round(avg, 2))
print("Xếp loại:", result)