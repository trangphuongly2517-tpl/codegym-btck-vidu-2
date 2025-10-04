can_nang = float(input("Nhập cân nặng (kg): "))
chieu_cao = float(input("Nhập chiều cao (m): "))

bmi = can_nang / (chieu_cao ** 2)

print(f"Chỉ số BMI của bạn là: {bmi:.2f}")

if bmi < 18.5:
    print("Phân loại: Thiếu cân")
elif 18.5 <= bmi < 24.9:
    print("Phân loại: Bình thường")
elif 25 <= bmi < 29.9:
    print("Phân loại: Thừa cân")
else:  # bmi >= 30
    print("Phân loại: Béo phì")
