text = "Python Programming"
print(text[0])    # Truy cập ký tự đầu tiên
print(text[-1])   # Truy cập ký tự cuối cùng
print(text[0:6])  # Cắt chuỗi từ ký tự 0 đến 5
print(text[:6])   # Cắt chuỗi từ đầu đến ký tự 5
print(text[7:])   # Cắt chuỗi từ ký tự 7 đến hết
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name
print(full_name)  # Kết quả: John Doe
words = ["Python", "is", "fun"]
sentence = " ".join(words)
print(sentence)  # Kết quả: Python is fun
name = "Alice"
age = 25
print(f"Tên: {name}, Tuổi: {age}")  # f-string
print("Tên: {}, Tuổi: {}".format(name, age))  # format()
text = "   Python Programming   "
print(text.upper())  # Chuyển thành chữ hoa
print(text.lower())  # Chuyển thành chữ thường
print(text.strip())  # Loại bỏ khoảng trắng hai bên
print(text.replace("Python", "Java"))  # Thay thế từ trong chuỗi
