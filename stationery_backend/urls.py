from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve as static_serve
import os
from rest_framework.routers import DefaultRouter
from shop.views import (
    check_coupon,
    ProductList, CartViewSet, MyCartView,
    checkout, register, login_view, logout_view,
    my_orders, order_detail,
    user_cancel_order, user_receive_order, user_return_order, user_delete_order,
    # Admin APIs
    admin_dashboard, admin_orders, admin_update_order,
    admin_products, admin_product_detail,
    admin_users, admin_ban_user, admin_unban_user,
    admin_reviews, admin_toggle_review, admin_delete_review,
    admin_coupons, admin_coupon_detail,
    my_profile, update_profile, spin_wheel, redeem_list, redeem_item_api, admin_give_tickets,
    my_coupons, my_spin_history, admin_spin_history, admin_spin_prizes, admin_update_spin_prize,
    public_spin_prizes, admin_staff_list, admin_create_staff, admin_delete_staff,
    public_promotions, admin_promotions, admin_delete_promotion,
    public_shop_config, admin_shop_config,
    public_reviews, create_review,
    admin_sellers, admin_approve_seller, admin_chat_list, admin_chat_detail
)
from shop.seller_views import (
    register_seller, seller_profile, seller_products, seller_product_detail,
    seller_orders, seller_update_order,
    seller_coupons, seller_delete_coupon, seller_reviews, seller_reply_review,
    seller_dashboard_stats, seller_chat
)

router = DefaultRouter()
router.register(r'cart-admin', CartViewSet, basename='cart-admin')

urlpatterns = [
    path('admin/', admin.site.urls),

    # Sản phẩm (public)
    path('api/products/', ProductList.as_view()),

    # Xác thực
    path('api/auth/register/', register),
    path('api/auth/login/', login_view),
    path('api/auth/logout/', logout_view),

    # Giỏ hàng
    path('api/my-cart/', MyCartView.as_view()),

    # Đơn hàng (user)
    path('api/orders/checkout/', checkout),
    path('api/my-orders/', my_orders),
    path('api/orders/<int:order_id>/', order_detail),
    path('api/orders/<int:order_id>/cancel/', user_cancel_order),
    path('api/orders/<int:order_id>/receive/', user_receive_order),
    path('api/orders/<int:order_id>/return/', user_return_order),
    path('api/orders/<int:order_id>/delete/', user_delete_order),

    # Coupon check (public)
    path('api/coupons/check/', check_coupon),

    # Loyalty & Rewards
    path('api/my-profile/', my_profile),
    path('api/update-profile/', update_profile),
    path('api/spin/', spin_wheel),
    path('api/redeem/', redeem_list),
    path('api/redeem/<int:item_id>/', redeem_item_api),
    path('api/spin-prizes/', public_spin_prizes),
    path('api/my-coupons/', my_coupons),
    path('api/my-spin-history/', my_spin_history),

    # ===== ADMIN APIs =====
    path('api/admin/dashboard/', admin_dashboard),

    # Đơn hàng admin
    path('api/admin/orders/', admin_orders),
    path('api/admin/orders/<int:order_id>/', admin_update_order),

    # Sản phẩm admin
    path('api/admin/products/', admin_products),
    path('api/admin/products/<int:product_id>/', admin_product_detail),

    # Người dùng admin
    path('api/admin/users/', admin_users),
    path('api/admin/users/<int:user_id>/ban/', admin_ban_user),
    path('api/admin/staff/', admin_staff_list),
    path('api/admin/staff/create/', admin_create_staff),
    path('api/admin/staff/<int:staff_id>/', admin_delete_staff),
    path('api/admin/users/<int:user_id>/unban/', admin_unban_user),

    # Promotions
    path('api/promotions/', public_promotions),
    path('api/admin/promotions/', admin_promotions),
    path('api/admin/promotions/<int:promo_id>/', admin_delete_promotion),
    
    # Đánh giá (public & user)
    path('api/reviews/product/<int:product_id>/', public_reviews),
    path('api/reviews/create/', create_review),

    # Đánh giá admin
    path('api/admin/reviews/', admin_reviews),
    path('api/admin/reviews/<int:review_id>/toggle/', admin_toggle_review),
    path('api/admin/reviews/<int:review_id>/', admin_delete_review),

    # Mã giảm giá admin
    path('api/admin/coupons/', admin_coupons),
    path('api/admin/coupons/<int:coupon_id>/', admin_coupon_detail),

    # Admin loyalty
    path('api/admin/give-tickets/', admin_give_tickets),
    path('api/admin/spin-history/', admin_spin_history),
    path('api/admin/spin-prizes/', admin_spin_prizes),
    path('api/admin/spin-prizes/<int:prize_id>/', admin_update_spin_prize),

    # Shop Config
    path('api/shop-config/', public_shop_config),
    path('api/admin/shop-config/', admin_shop_config),

    # Quản lý người bán admin
    path('api/admin/sellers/', admin_sellers),
    path('api/admin/sellers/<int:seller_id>/approve/', admin_approve_seller),
    path('api/admin/chat/', admin_chat_list),
    path('api/admin/chat/<int:seller_id>/', admin_chat_detail),

    # Seller APIs
    path('api/seller/register/', register_seller),
    path('api/seller/profile/', seller_profile),
    path('api/seller/products/', seller_products),
    path('api/seller/products/<int:product_id>/', seller_product_detail),
    path('api/seller/orders/', seller_orders),
    path('api/seller/orders/<int:order_id>/', seller_update_order),
    path('api/seller/coupons/', seller_coupons),
    path('api/seller/coupons/<int:coupon_id>/', seller_delete_coupon),
    path('api/seller/reviews/', seller_reviews),
    path('api/seller/reviews/<int:review_id>/reply/', seller_reply_review),
    path('api/seller/dashboard/', seller_dashboard_stats),
    path('api/seller/chat/', seller_chat),

    # Router
    path('api/', include(router.urls)),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Serve frontend HTML templates
    TEMPLATES_DIR = os.path.join(settings.BASE_DIR, 'templates')
    urlpatterns += [
        re_path(r'^(?P<path>.*)$', static_serve, {'document_root': TEMPLATES_DIR}),
    ]