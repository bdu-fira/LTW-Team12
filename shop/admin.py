from django.contrib import admin
from .models import Product, CartItem, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock') # Hiển thị các cột này trong bảng danh sách
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'customer_name', 'total_price', 'created_at', 'is_paid']
    list_filter = ['is_paid', 'created_at', 'user']
    search_fields = ['customer_name', 'email']
    inlines = [OrderItemInline] # Hiển thị các món đồ ngay trong chi tiết đơn hàng
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'session_id') # Hiển thị 3 cột này cho dễ nhìn

from .models import UserProfile, SpinPrize, RedeemItem, SpinHistory, SellerProfile, SellerCoupon

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'tier', 'points', 'total_spent', 'spin_tickets')
    search_fields = ('user__username',)

@admin.register(SpinPrize)
class SpinPrizeAdmin(admin.ModelAdmin):
    list_display = ('name', 'prize_type', 'probability', 'points_reward')
    list_filter = ('prize_type',)
    search_fields = ('name',)

@admin.register(RedeemItem)
class RedeemItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'item_type', 'points_required', 'min_tier', 'is_active')
    list_filter = ('item_type', 'min_tier', 'is_active')
    search_fields = ('name',)
@admin.register(SpinHistory)
class SpinHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'prize_name', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'prize_name')

@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ('store_name', 'user', 'is_approved', 'created_at')
    list_filter = ('is_approved',)
    search_fields = ('store_name', 'user__username', 'phone')

@admin.register(SellerCoupon)
class SellerCouponAdmin(admin.ModelAdmin):
    list_display = ('code', 'seller', 'discount_percent', 'is_active', 'expires_at')
    list_filter = ('is_active', 'seller')
    search_fields = ('code', 'seller__store_name')
