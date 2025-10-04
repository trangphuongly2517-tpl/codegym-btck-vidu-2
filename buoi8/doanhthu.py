orders = [
    ["A001", "USB Cable", 3, 4.5],
    ["A002", "Keyboard", 1, 25.0],
    ["A003", "Mouse", 2, "not_a_price"],     # sai kiểu
    ["A004", "Monitor", None, 120.0],        # thiếu quantity
    ["A005", "Laptop Stand", 2, 19.99]
]

# Khởi tạo biến thống kê
total_orders = 0
invalid_rows = 0
total_revenue = 0.0
max_item_value = 0.0

for order in orders:
    # 1. Kiểm tra đủ 4 phần tử
    if len(order) != 4:
        invalid_rows += 1
        continue

    order_id, product_name, quantity, unit_price = order

    if not isinstance(order_id, str):
        invalid_rows += 1
        continue
    if not isinstance(product_name, str):
        invalid_rows += 1
        continue
    if not isinstance(quantity, int) or quantity <= 0:
        invalid_rows += 1
        continue
    if not (isinstance(unit_price, (int, float)) and unit_price > 0):
        invalid_rows += 1
        continue

    line_value = quantity * unit_price
    total_revenue += line_value
    if line_value > max_item_value:
        max_item_value = line_value
    total_orders += 1

print(f"Valid orders: {total_orders}")
print(f"Invalid rows: {invalid_rows}")
print(f"Total revenue: {total_revenue:.2f}")
print(f"Max order value: {max_item_value:.2f}")
