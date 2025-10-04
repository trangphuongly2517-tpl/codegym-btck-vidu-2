import random
import string
import datetime

def generate_code(length=8):
    """Sinh mã coupon ngẫu nhiên gồm chữ in hoa và số"""
    chars = string.ascii_uppercase + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def create_coupons(n, discount, days_valid):
    """Tạo n coupon không trùng mã"""
    coupons = []
    today = datetime.date.today()

    while len(coupons) < n:
        code = generate_code()
        # tránh trùng mã
        if any(c[0] == code for c in coupons):
            continue

        expiry_date = today + datetime.timedelta(days=days_valid)
        expiry_date_str = expiry_date.strftime("%Y-%m-%d")

        coupons.append([code, discount, expiry_date_str])

    return coupons

def is_valid(expiry_date_str, now):
    """Kiểm tra mã còn hạn hay không"""
    expiry = datetime.datetime.strptime(expiry_date_str, "%Y-%m-%d").date()
    return now <= expiry
