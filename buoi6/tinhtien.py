cart = [
    {"name": "Laptop", "price": 1500},
    {"name": "Chuột", "price": 20},
    {"name": "Bàn phím", "price": 45}
]

print("Danh sách sản phẩm trong giỏ hàng:")
total = 0  

for item in cart:
    print(f"{item['name']}: {item['price']} VNĐ")
    total += item["price"]  

print(f"Tổng tiền giỏ hàng: {total} VNĐ")
