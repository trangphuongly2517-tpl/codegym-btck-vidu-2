diem = float(input("Nhập điểm: "))

print(f"Điểm của bạn là: {diem}")

match diem:
    case _ if diem >= 8.5:
        print("Xếp loại: Giỏi")
    case _ if 7.0 <= diem < 8.5:
        print("Xếp loại: Khá")
    case _ if 5.0 <= diem < 7.0:
        print("Xếp loại: Trung bình")
    case _ if diem < 5.0:
        print("Xếp loại: Yếu")
