import os, sys, django

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stationery_backend.settings')
django.setup()

from shop.models import SpinPrize

# Clear existing prizes
SpinPrize.objects.all().delete()

# Create 8 diverse prizes to make the wheel look amazing
prizes = [
    {"name": "Giải Đặc Biệt (Xe Máy/iPhone)", "type": "grand", "prob": 0.0001, "points": 0},
    {"name": "Cộng 10 Điểm", "type": "points", "prob": 20.0, "points": 10},
    {"name": "Thêm 1 Lượt Quay", "type": "ticket", "prob": 15.0, "points": 0},
    {"name": "Chúc May Mắn Lần Sau", "type": "none", "prob": 30.0, "points": 0},
    {"name": "Cộng 50 Điểm", "type": "points", "prob": 5.0, "points": 50},
    {"name": "Thêm 2 Lượt Quay", "type": "ticket", "prob": 5.0, "points": 0},
    {"name": "Gần Trúng Rồi", "type": "none", "prob": 20.0, "points": 0},
    {"name": "Cộng 100 Điểm", "type": "points", "prob": 4.9999, "points": 100},
]

for p in prizes:
    SpinPrize.objects.create(
        name=p["name"],
        prize_type=p["type"],
        probability=p["prob"],
        points_reward=p["points"],
        target_tier="all"
    )

print("Updated 8 prizes successfully!")
