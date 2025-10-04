import math
import random
import datetime

print("Các module đã được nhập thành công!")
num = 16
print(f"Căn bậc hai của {num} là: {math.sqrt(num)}")
print(f"Giai thừa của 5 là: {math.factorial(5)}")
print(f"Số pi: {math.pi}")
print(f"Số ngẫu nhiên từ 1 đến 100: {random.randint(1, 100)}")
fruits = ["Táo", "Chuối", "Cam", "Dưa hấu"]
print(f"Trái cây được chọn ngẫu nhiên: {random.choice(fruits)}")
now = datetime.datetime.now()
print(f"Thời gian hiện tại: {now}")
print(f"Ngày tháng năm định dạng: {now.strftime('%Y-%m-%d %H:%M:%S')}")