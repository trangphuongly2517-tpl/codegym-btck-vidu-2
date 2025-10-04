while True:
    # Bước 2: Nhập địa chỉ email từ người dùng
    email = input("Nhập địa chỉ email: ").strip()  # loại bỏ khoảng trắng đầu/cuối
    
    # Bước 3: Kiểm tra định dạng email hợp lệ
    if "@" in email and "." in email:
        at_index = email.find("@")
        dot_index = email.rfind(".")
        
        # Đảm bảo @ xuất hiện trước ., và không nằm đầu/cuối
        if 0 < at_index < dot_index < len(email) - 1:
            # Bước 4: Chuẩn hóa email
            email = email.lower()
            
            # Bước 5: Hiển thị kết quả
            print("✅ Email hợp lệ:", email)
            break
        else:
            print("❌ Lỗi: Định dạng email không hợp lệ. Vui lòng nhập lại!\n")
    else:
        print("❌ Lỗi: Email phải chứa '@' và '.'\n")
