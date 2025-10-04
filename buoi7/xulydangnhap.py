def parse_logs(logs):
    success_count = 0
    fail_count = 0
    consecutive_fails = 0

    for line in logs:
        if line.startswith("#"):
            continue
        if line.strip() == "":
            pass
            continue
        if line.strip() == "END":
            break
        parts = line.split(",")
        if len(parts) != 3:
            continue 

        time, user, status = parts

        if status == "SUCCESS":
            success_count += 1
            consecutive_fails = 0  
        elif status == "FAIL":
            fail_count += 1
            consecutive_fails += 1
            if consecutive_fails == 5:
                print("Cảnh báo: quá nhiều lần fail liên")
                break
        else:
            continue  
    print("Tổng SUCCESS:", success_count)
    print("Tổng FAIL:", fail_count)


# --- Test với logs_1 ---
logs_1 = [
    "# system boot",
    "2025-08-21T09:00:00Z,alice,SUCCESS",
    "2025-08-21T09:01:00Z,bob,FAIL",
    "2025-08-21T09:01:10Z,bob,FAIL",
    "2025-08-21T09:01:20Z,bob,FAIL",
    "",
    "2025-08-21T09:01:30Z,bob,FAIL",
    "2025-08-21T09:01:40Z,carol,SUCCESS",
    "2025-08-21T09:01:50Z,bob,FAIL",
    "END",
    "2025-08-21T09:02:00Z,alice,FAIL",
]

logs_2 = [
    "# system boot",
    "2025-08-21T09:00:00Z,alice,SUCCESS",
    "2025-08-21T09:01:00Z,bob,FAIL",
    "2025-08-21T09:01:10Z,bob,FAIL",
    "2025-08-21T09:01:20Z,bob,FAIL",
    "2025-08-21T09:01:30Z,bob,FAIL",
    "2025-08-21T09:01:30Z,bob,FAIL",
    "",
    "2025-08-21T09:01:30Z,bob,FAIL",
    "2025-08-21T09:01:40Z,carol,SUCCESS",
    "2025-08-21T09:01:50Z,bob,FAIL",
    "END",
    "2025-08-21T09:02:00Z,alice,FAIL",
]

print("----LOG 1----")
parse_logs(logs_1)

print("\n----LOG 2----")
parse_logs(logs_2)
