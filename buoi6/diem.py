danh_sach_diem = [7.5, 8.0, 6.0, 9.0, 5.5]

tong_diem = 0
so_sinh_vien_gioi = 0
so_sinh_vien = 0   
stt = 1           
for diem in danh_sach_diem:
    print("Điểm sinh viên", diem)
    tong_diem = tong_diem + diem        
    so_sinh_vien = so_sinh_vien + 1    
    if diem >= 8:                      
        so_sinh_vien_gioi = so_sinh_vien_gioi + 1
   
diem_trung_binh = tong_diem / so_sinh_vien
print("Điểm trung bình của lớp:", round(diem_trung_binh, 2))
print("Số sinh viên có điểm >= 8:", so_sinh_vien_gioi)
