from datetime import datetime
import time

log_data = [
    ("INFO", "Server started"),
    ("WARN", "High memory usage"),
    ("ERROR", "Connection lost")
]

for level, message in log_data:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{now}]\t{level}\t{message}")
    time.sleep(1)   # nghỉ 1 giây để thấy thời gian thay đổi
