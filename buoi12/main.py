import datetime
from coupon_utils import create_coupons, is_valid

# Tạo danh sách coupon
coupons = create_coupons(n=7, discount=10, days_valid=7)

print("=== DANH SÁCH COUPON ===")
for code, discount, expiry in coupons:
    print(f"CODE={code} | Discount={discount}% | Expires={expiry}")

# Người dùng nhập mã
user_code = input("\nNhập mã coupon cần kiểm tra: ").strip().upper()
now = datetime.date.today()

# Tìm coupon
found = next((c for c in coupons if c[0] == user_code), None)

if found:
    code, discount, expiry = found
    status = "VALID" if is_valid(expiry, now) else "EXPIRED"
    print(f"\nCODE={code} | Discount={discount}% | Expires={expiry} | Status={status}")
else:
    print("\n❌ Mã không tồn tại!")
