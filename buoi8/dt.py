orders = [
    ["A001", "USB Cable", 3, 4.5],
    ["A002", "Keyboard", 1, 25.0],
    ["A003", "Mouse", 2, "not_a_price"],
    ["A004", "Monitor", None, 120.0],
    ["A005", "Laptop Stand", 2, 19.99],
    ["A006", "Webcam", 5, 30.0],
    ["A007", "Microphone", 1, 55.50]
]

total_revenue = 0
max_item_value = 0
total_valid_orders = 0
invalid_rows = 0

for order in orders:
    if len(order) != 4:
        invalid_rows += 1
        continue 

    order_id = order[0]
    product_name = order[1]
    quantity = order[2]
    unit_price = order[3]

    if not (isinstance(order_id, str) and len(order_id) > 0 and
            isinstance(product_name, str) and len(product_name) > 0):
        invalid_rows += 1
        continue

    # Điều kiện 3b: quantity là số nguyên dương
    if not (isinstance(quantity, int) and quantity > 0):
        invalid_rows += 1
        continue

    # Điều kiện 3c: unit_price là số (int hoặc float) dương
    if not ((isinstance(unit_price, int) or isinstance(unit_price, float)) and unit_price > 0):
        invalid_rows += 1
        continue

    # Nếu tất cả các điều kiện trên đều hợp lệ, thực hiện tính toán
    total_valid_orders += 1
    line_value = quantity * unit_price
    
    total_revenue += line_value
    
    if line_value > max_item_value:
        max_item_value = line_value

# In báo cáo cuối cùng
print(f"Valid orders: {total_valid_orders}")
print(f"Invalid rows: {invalid_rows}")
print(f"Total revenue: {total_revenue:.2f}")
print(f"Max order value: {max_item_value:.2f}")