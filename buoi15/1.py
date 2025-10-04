logs = [
  "2025-09-16 10:05:12 | user=alice | ip=192.168.1.10",
  "2025-09-16 10:06:03 | user=bob | ip=10.0.0.5",
]

print(f'{"User":<10}{"IP":<15}')  # in tiêu đề bảng

for log in logs:
    parts = log.split("|")        # tách theo dấu |
    user = parts[1].split("=")[1].strip()  # lấy user
    ip = parts[2].split("=")[1].strip()    # lấy ip
    print(f'{user:<10}{ip:<15}')
