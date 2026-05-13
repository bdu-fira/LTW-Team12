import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\shop\models.py"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Product Model
product_replacement = """class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Tên sản phẩm")
    seller = models.ForeignKey('SellerProfile', on_delete=models.CASCADE, null=True, blank=True, related_name='products')
    price = models.IntegerField(verbose_name="Giá bán (VNĐ)")
    stock = models.IntegerField(verbose_name="Số lượng kho")
    description = models.TextField(blank=True, verbose_name="Mô tả sản phẩm")
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, default='', verbose_name="Danh mục")
    is_active = models.BooleanField(default=True, verbose_name="Đang bán")

    def __str__(self):
        return self.name"""

content = re.sub(r'class Product\(models\.Model\):.*?def __str__\(self\):\n        return self\.name', product_replacement, content, flags=re.DOTALL)

# 2. OrderItem Model
orderitem_replacement = """class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    seller = models.ForeignKey('SellerProfile', on_delete=models.SET_NULL, null=True, blank=True, related_name='order_items')
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=0)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"""

content = re.sub(r'class OrderItem\(models\.Model\):.*?def __str__\(self\):\n        return f"\{self\.product\.name\} x \{self\.quantity\}"', orderitem_replacement, content, flags=re.DOTALL)

# 3. Review Model
review_replacement = """class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=5)
    comment = models.TextField()
    reply = models.TextField(blank=True, null=True, verbose_name="Phản hồi của người bán")
    created_at = models.DateTimeField(auto_now_add=True)
    is_hidden = models.BooleanField(default=False, verbose_name="Ẩn đánh giá")

    def __str__(self):
        return f"Review by {self.user.username} on {self.product.name}\""""

content = re.sub(r'class Review\(models\.Model\):.*?def __str__\(self\):\n        return f"Review by \{self\.user\.username\} on \{self\.product\.name\}"', review_replacement, content, flags=re.DOTALL)

# 4. Append Seller Models
seller_models = """

# ================= SELLER MODELS =================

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
"""

if "SellerProfile" not in content:
    content += seller_models

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done patching models")
