import os

with open(r'c:\Users\Hieu\Downloads\WEB b2\shop\views.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('from .models import Product, CartItem, Order, OrderItem, Review, Coupon, UserProfile, SpinPrize, RedeemItem', 'from .models import Product, CartItem, Order, OrderItem, Review, Coupon, UserProfile, SpinPrize, RedeemItem, SpinHistory')

with open(r'c:\Users\Hieu\Downloads\WEB b2\shop\views.py', 'w', encoding='utf-8') as f:
    f.write(content)
