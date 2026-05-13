import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stationery_backend.settings')
django.setup()
from shop.models import Product

mapping = {
    'bút': 'products/but.jpg',
    'kéo': 'products/keo.jpg',
    'máy tính': 'products/may_tinh_casino_fx.jpg',
    'thước': 'products/thuoc.jpg'
}

updated = 0
for p in Product.objects.all():
    name_lower = p.name.lower()
    for key, path in mapping.items():
        if key in name_lower:
            p.image = path
            p.save()
            updated += 1
            print(f'Updated {p.name} with {path}')
            break

print(f'Total updated: {updated}')
