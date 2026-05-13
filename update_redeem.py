import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "stationery_backend.settings")
django.setup()

from shop.models import RedeemItem

# Nâng giá các sản phẩm hiện tại lên
items = RedeemItem.objects.all()
for item in items:
    if "Bút" in item.name or "Sổ" in item.name or "Vở" in item.name or "Mã" in item.name:
        item.points_required = int(item.points_required * 1.5) # Tăng giá lên 50%
    else:
        item.points_required = int(item.points_required * 1.5)
    item.save()

# Thêm các sản phẩm mới
new_items = [
    {"name": "Combo 5 Vở kẻ ngang 200 trang", "points_required": 2500, "item_type": "product", "coupon_discount": None},
    {"name": "Bút bi nước mực xanh (Hộp 12 chiếc)", "points_required": 1500, "item_type": "product", "coupon_discount": None},
    {"name": "Sổ tay Planner 2026 cao cấp", "points_required": 3500, "item_type": "product", "coupon_discount": None},
    {"name": "Hộp bút đa năng", "points_required": 1800, "item_type": "product", "coupon_discount": None},
    {"name": "Voucher Giảm 50K", "points_required": 5000, "item_type": "coupon", "coupon_discount": 50},
]

for data in new_items:
    RedeemItem.objects.create(
        name=data["name"],
        points_required=data["points_required"],
        item_type=data["item_type"],
        coupon_discount=data["coupon_discount"]
    )

print("Đã cập nhật giá đổi điểm và thêm quà tặng mới thành công!")

print("Đã cập nhật giá đổi điểm và thêm quà tặng mới thành công!")
