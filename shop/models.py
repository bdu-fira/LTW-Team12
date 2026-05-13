from django.db import models
from django.conf import settings
from django.contrib.auth.models import User
class SellerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='seller_profile')
    store_name = models.CharField(max_length=200, verbose_name="Tên Shop")
    logo = models.ImageField(upload_to='seller_logos/', blank=True, null=True)
    description = models.TextField(blank=True, verbose_name="Mô tả shop")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Số điện thoại")
    address = models.CharField(max_length=500, blank=True, verbose_name="Địa chỉ lấy/trả hàng")
    policies = models.TextField(blank=True, verbose_name="Chính sách shop")
    is_approved = models.BooleanField(default=False, verbose_name="Đã duyệt")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.store_name

class SellerCoupon(models.Model):
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='coupons')
    code = models.CharField(max_length=50, unique=True)
    discount_percent = models.IntegerField(default=10)
    max_uses = models.IntegerField(default=100)
    used_count = models.IntegerField(default=0)
    min_order_value = models.IntegerField(default=0, verbose_name="Giá trị đơn tối thiểu")
    is_active = models.BooleanField(default=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.seller.store_name} - {self.code}"

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Tên sản phẩm")
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, null=True, blank=True, related_name='products')
    price = models.IntegerField(verbose_name="Giá bán (VNĐ)")
    stock = models.IntegerField(verbose_name="Số lượng kho")
    description = models.TextField(blank=True, verbose_name="Mô tả sản phẩm")
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, default='', verbose_name="Danh mục")
    is_active = models.BooleanField(default=True, verbose_name="Đang bán")

    def __str__(self):
        return self.name


class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    session_id = models.CharField(max_length=100, db_index=True)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"


class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Chờ xử lý'),
        ('confirmed', 'Đã xác nhận'),
        ('shipping', 'Đang giao'),
        ('delivered', 'Đã giao'),
        ('cancelled', 'Đã hủy'),
    ]
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    customer_name = models.CharField(max_length=255)
    email = models.EmailField()
    address = models.TextField(blank=True, default='')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Trạng thái")
    note = models.TextField(blank=True, default='', verbose_name="Ghi chú admin")

    def __str__(self):
        return f"Order {self.id} - {self.customer_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    seller = models.ForeignKey(SellerProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='order_items')
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=0)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"


class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=5)
    comment = models.TextField()
    reply = models.TextField(blank=True, null=True, verbose_name="Phản hồi của người bán")
    created_at = models.DateTimeField(auto_now_add=True)
    is_hidden = models.BooleanField(default=False, verbose_name="Ẩn đánh giá")

    def __str__(self):
        return f"Review by {self.user.username} on {self.product.name}"


class Coupon(models.Model):
    code = models.CharField(max_length=50, unique=True, verbose_name="Mã giảm giá")
    discount_percent = models.IntegerField(default=10, verbose_name="% giảm")
    max_uses = models.IntegerField(default=1, verbose_name="Số lần dùng tối đa")
    used_count = models.IntegerField(default=0, verbose_name="Đã dùng")
    assigned_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Cấp cho user")
    is_active = models.BooleanField(default=True, verbose_name="Còn hiệu lực")
    expires_at = models.DateTimeField(null=True, blank=True, verbose_name="Hết hạn")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.code} - {self.discount_percent}%"


class BannedUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='ban_info')
    reason = models.TextField(verbose_name="Lý do ban")
    banned_at = models.DateTimeField(auto_now_add=True)
    banned_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='bans_issued')

    def __str__(self):
        return f"Banned: {self.user.username}"

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_spent = models.DecimalField(max_digits=12, decimal_places=0, default=0, verbose_name="Tổng chi tiêu")
    points = models.IntegerField(default=0, verbose_name="Điểm thưởng")
    spin_tickets = models.IntegerField(default=0, verbose_name="Lượt quay")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Ảnh đại diện")
    default_address = models.CharField(max_length=500, blank=True, default='', verbose_name="Địa chỉ mặc định")

    @property
    def tier(self):
        if self.total_spent >= 10000000:
            return 'Bạch Kim'
        elif self.total_spent >= 1000000:
            return 'Vàng'
        elif self.total_spent >= 100000:
            return 'Bạc'
        elif self.total_spent > 0:
            return 'Đồng'
        return 'Mới lập'

    @property
    def tier_discount(self):
        if self.total_spent >= 10000000: return 20
        elif self.total_spent >= 1000000: return 15
        elif self.total_spent >= 100000: return 10
        elif self.total_spent > 0: return 5
        return 0

    def __str__(self):
        return f"{self.user.username} - {self.tier}"

class SpinPrize(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tên phần thưởng")
    probability = models.FloatField(help_text="Tỷ lệ trúng (%)")
    prize_type = models.CharField(max_length=20, choices=[
        ('none', 'Chúc may mắn'), 
        ('ticket', 'Thêm lượt quay'), 
        ('points', 'Điểm thưởng'),
        ('product', 'Sản phẩm'), 
        ('grand', 'Giải đặc biệt')
    ], default='none')
    product = models.ForeignKey('Product', null=True, blank=True, on_delete=models.SET_NULL)
    points_reward = models.IntegerField(default=0, help_text="Điểm thưởng nếu loại là points")
    image = models.ImageField(upload_to='prizes/', blank=True, null=True)
    target_tier = models.CharField(max_length=50, default='all', choices=[
        ('all', 'Tất cả'),
        ('Đồng', 'Đồng'),
        ('Bạc', 'Bạc'),
        ('Vàng', 'Vàng'),
        ('Bạch Kim', 'Bạch Kim')
    ], verbose_name="Dành cho hạng")

    def __str__(self):
        return f"{self.name} ({self.probability}%) - {self.target_tier}"

class RedeemItem(models.Model):
    name = models.CharField(max_length=200, verbose_name="Tên quà tặng")
    points_required = models.IntegerField(verbose_name="Điểm yêu cầu")
    item_type = models.CharField(max_length=20, choices=[
        ('product', 'Sản phẩm'), 
        ('coupon', 'Mã giảm giá')
    ])
    product = models.ForeignKey('Product', null=True, blank=True, on_delete=models.CASCADE)
    coupon_discount = models.IntegerField(null=True, blank=True, help_text="% giảm giá")
    min_tier = models.CharField(max_length=50, default='Mới lập', help_text="Hạng tối thiểu để đổi")
    image = models.ImageField(upload_to='redeem/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.points_required} điểm"

class SpinHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='spin_history')
    prize_name = models.CharField(max_length=200, verbose_name="Tên phần thưởng")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày quay")

    def __str__(self):
        return f"{self.user.username} - {self.prize_name}"

class Promotion(models.Model):
    title = models.CharField(max_length=200, verbose_name="Tiêu đề")
    content = models.TextField(verbose_name="Nội dung")
    start_date = models.DateTimeField(null=True, blank=True, verbose_name="Ngày bắt đầu")
    end_date = models.DateTimeField(null=True, blank=True, verbose_name="Ngày kết thúc")
    promo_type = models.CharField(max_length=50, default='event')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ShopConfig(models.Model):
    """Singleton model – chỉ có 1 dòng lưu cấu hình shop."""
    shop_name    = models.CharField(max_length=200, default='ToolShop')
    hotline      = models.CharField(max_length=50, blank=True, default='')
    email        = models.CharField(max_length=200, blank=True, default='')
    address      = models.CharField(max_length=500, blank=True, default='')
    slogan       = models.CharField(max_length=300, blank=True, default='')
    website      = models.CharField(max_length=300, blank=True, default='')
    facebook     = models.CharField(max_length=300, blank=True, default='')
    zalo         = models.CharField(max_length=100, blank=True, default='')
    email_from   = models.CharField(max_length=200, blank=True, default='')
    email_display_name = models.CharField(max_length=200, blank=True, default='ToolShop')
    email_subject = models.CharField(max_length=300, blank=True, default='Xác nhận đơn hàng')
    email_template = models.TextField(blank=True, default='')

    class Meta:
        verbose_name = 'Cấu hình Shop'

    def __str__(self):
        return self.shop_name

class ChatMessage(models.Model):
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='messages')
    sender_is_admin = models.BooleanField(default=False, verbose_name="Là Admin gửi")
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{'Admin' if self.sender_is_admin else self.seller.store_name}: {self.message[:20]}"
