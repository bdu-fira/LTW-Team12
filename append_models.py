import os

filepath = r"c:\Users\Hieu\Downloads\WEB b2\shop\models.py"

with open(filepath, 'a', encoding='utf-8') as f:
    f.write('''

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    total_spent = models.DecimalField(max_digits=12, decimal_places=0, default=0, verbose_name="Tổng chi tiêu")
    points = models.IntegerField(default=0, verbose_name="Điểm thưởng")
    spin_tickets = models.IntegerField(default=0, verbose_name="Lượt quay")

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

    def __str__(self):
        return f"{self.name} ({self.probability}%)"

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
''')

print("Models appended successfully")
