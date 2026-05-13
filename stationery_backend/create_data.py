import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stationery_backend.settings')
django.setup()

from shop.models import Product

products = [
    {'name': 'Bút bi Thiên Long', 'price': 5000, 'stock': 100, 
     'description': 'Bút bi mực xanh, viết êm, không nhòe'},
    {'name': 'Vở học sinh 200 trang', 'price': 15000, 'stock': 50,
     'description': 'Vở kẻ ngang, giấy trắng chất lượng cao'},
    {'name': 'Thước kẻ 20cm', 'price': 3000, 'stock': 200,
     'description': 'Thước nhựa trong suốt, chia vạch rõ'},
    {'name': 'Máy tính Casio FX-580VN', 'price': 450000, 'stock': 30,
     'description': 'Máy tính khoa học, được phép sử dụng trong kỳ thi'},
    {'name': 'Kéo văn phòng', 'price': 25000, 'stock': 80,
     'description': 'Kéo inox không gỉ, lưỡi sắc bén'},
]

for p in products:
    obj, created = Product.objects.get_or_create(
        name=p['name'],
        defaults=p
    )
    if created:
        print(f'✅ Đã tạo: {p["name"]}')
    else:
        print(f'⚠️ Đã tồn tại: {p["name"]}')

print(f'\n📦 Tổng số sản phẩm: {Product.objects.count()}')