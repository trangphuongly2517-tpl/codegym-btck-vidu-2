products = [
    ["Apple", 2, 5000],
    ["Milk", 1, 12000],
    ["Bread", 3, 7000]
]

print("*** SHOP XYZ RECEIPT ***")
print("Tên SP\tSL \t Giá")

total = 0

for name, qty, price in products:
    print(f"{name}\t{qty}\t{price}")
    total += qty * price

print("Tổng cộng:\t", total)
