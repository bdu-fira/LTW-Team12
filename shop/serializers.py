from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Product, CartItem, Order, OrderItem, Review, Coupon, BannedUser


class ProductSerializer(serializers.ModelSerializer):
    seller_store_name = serializers.CharField(source='seller.store_name', read_only=True)

    class Meta:
        model = Product
        fields = '__all__'


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'session_id', 'total_price']

    def get_total_price(self, obj):
        return obj.product.price * obj.quantity

    def create(self, validated_data):
        product_id = validated_data.pop('product_id')
        product = Product.objects.get(id=product_id)
        validated_data['product'] = product
        return CartItem.objects.create(**validated_data)


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'password2', 'email']

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Tên đăng nhập đã tồn tại")
        return value

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password2": "Mật khẩu không khớp"})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price = serializers.IntegerField(source='product.price', read_only=True)
    product_image = serializers.ImageField(source='product.image', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'product_price', 'product_image', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    status_display = serializers.SerializerMethodField()
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'customer_name', 'email', 'address',
            'total_price', 'created_at', 'is_paid',
            'status', 'status_display', 'note', 'username', 'items'
        ]

    def get_status_display(self, obj):
        labels = {
            'pending': 'Chờ xử lý', 'confirmed': 'Đã xác nhận',
            'shipping': 'Đang giao', 'delivered': 'Đã giao', 'cancelled': 'Đã hủy'
        }
        return labels.get(obj.status, obj.status)


class ReviewSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'product', 'product_name', 'user', 'username', 'rating', 'comment', 'created_at', 'is_hidden']


class CouponSerializer(serializers.ModelSerializer):
    assigned_username = serializers.CharField(source='assigned_user.username', read_only=True)

    class Meta:
        model = Coupon
        fields = ['id', 'code', 'discount_percent', 'max_uses', 'used_count',
                  'assigned_user', 'assigned_username', 'is_active', 'expires_at', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    is_banned = serializers.SerializerMethodField()
    ban_reason = serializers.SerializerMethodField()
    order_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'date_joined', 'is_active',
                  'is_staff', 'is_banned', 'ban_reason', 'order_count']

    def get_is_banned(self, obj):
        return hasattr(obj, 'ban_info')

    def get_ban_reason(self, obj):
        return obj.ban_info.reason if hasattr(obj, 'ban_info') else None

    def get_order_count(self, obj):
        return obj.order_set.count()