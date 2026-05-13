from rest_framework import viewsets, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
import logging
logger = logging.getLogger(__name__)
from .models import Product, CartItem, Order, OrderItem, Review, Coupon, BannedUser, UserProfile, SpinPrize, RedeemItem, SpinHistory, Promotion, ShopConfig, SellerProfile, ChatMessage
from .serializers import (
    ProductSerializer, CartItemSerializer, RegisterSerializer,
    OrderSerializer, ReviewSerializer, CouponSerializer, UserSerializer
)
from django.conf import settings


# ==================== HELPER ====================
def is_admin(user):
    return user.is_authenticated and (user.is_staff or user.is_superuser)


# ==================== PUBLIC APIs ====================

class ProductList(generics.ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True)
        search = self.request.query_params.get('search')
        category = self.request.query_params.get('category')
        if search:
            qs = qs.filter(name__icontains=search)
        if category:
            qs = qs.filter(category__icontains=category)
        return qs


class CartViewSet(viewsets.ModelViewSet):
    queryset = CartItem.objects.all()
    serializer_class = CartItemSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        session_id = self.request.query_params.get('session_id')
        if session_id:
            return CartItem.objects.filter(session_id=session_id)
        return CartItem.objects.none()

    def create(self, request, *args, **kwargs):
        try:
            product_id = request.data.get('product_id') or request.data.get('product')
            session_id = request.data.get('session_id')
            quantity = int(request.data.get('quantity', 1))

            if not product_id:
                return Response({"error": "Thiếu product_id"}, status=400)
            if not session_id:
                return Response({"error": "Thiếu session_id"}, status=400)

            try:
                product = Product.objects.get(id=product_id)
            except Product.DoesNotExist:
                return Response({"error": f"Sản phẩm không tồn tại"}, status=404)

            cart_item, created = CartItem.objects.get_or_create(
                session_id=session_id, product=product,
                defaults={'quantity': quantity}
            )
            if not created:
                cart_item.quantity += quantity
                cart_item.save()

            serializer = self.get_serializer(cart_item)
            return Response(serializer.data, status=201 if created else 200)
        except Exception as e:
            return Response({"error": str(e)}, status=500)

    def update(self, request, *args, **kwargs):
        try:
            cart_item = CartItem.objects.get(id=kwargs.get('pk'))
            quantity = request.data.get('quantity')
            if quantity is not None:
                cart_item.quantity = int(quantity)
                if cart_item.quantity <= 0:
                    cart_item.delete()
                    return Response(status=204)
                cart_item.save()
            return Response(self.get_serializer(cart_item).data)
        except CartItem.DoesNotExist:
            return Response({"error": "Không tìm thấy"}, status=404)

    def destroy(self, request, *args, **kwargs):
        try:
            CartItem.objects.get(id=kwargs.get('pk')).delete()
            return Response(status=204)
        except CartItem.DoesNotExist:
            return Response({"error": "Không tìm thấy"}, status=404)


class MyCartView(generics.ListAPIView):
    serializer_class = CartItemSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        session_id = self.request.query_params.get('session_id')
        if session_id:
            return CartItem.objects.filter(session_id=session_id).select_related('product')
        return CartItem.objects.none()


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"message": "Đăng ký thành công!", "token": token.key, "username": user.username}, status=201)
    return Response(serializer.errors, status=400)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username = request.data.get('username', '').strip()
    password = request.data.get('password', '').strip()

    if not username or not password:
        return Response({"error": "Vui lòng nhập đầy đủ thông tin"}, status=400)

    user = authenticate(username=username, password=password)
    if not user:
        return Response({"error": "Tài khoản hoặc mật khẩu không chính xác"}, status=400)

    # Kiểm tra ban
    if hasattr(user, 'ban_info'):
        return Response({"error": f"Tài khoản bị khóa: {user.ban_info.reason}"}, status=403)

    token, _ = Token.objects.get_or_create(user=user)
    return Response({
        "token": token.key,
        "username": user.username,
        "email": user.email,
        "is_admin": user.is_staff or user.is_superuser,
        "message": "Đăng nhập thành công!"
    })


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    try:
        request.user.auth_token.delete()
    except Exception:
        pass
    return Response({"message": "Đăng xuất thành công!"})


@api_view(['POST'])
@permission_classes([AllowAny])
def checkout(request):
    data = request.data
    session_id = data.get('session_id')
    if not session_id:
        return Response({"error": "Thiếu session_id"}, status=400)

    cart_items = CartItem.objects.filter(session_id=session_id).select_related('product')
    if not cart_items.exists():
        return Response({"error": "Giỏ hàng trống!"}, status=400)

    # Áp mã giảm giá nếu có
    coupon_code = data.get('coupon_code', '')
    discount = 0
    if coupon_code:
        try:
            coupon = Coupon.objects.get(code=coupon_code, is_active=True)
            if coupon.used_count < coupon.max_uses:
                discount = coupon.discount_percent
                coupon.used_count += 1
                coupon.save()
        except Coupon.DoesNotExist:
            pass

    current_user = request.user if request.user.is_authenticated else None
    
    tier_discount = 0
    profile = None
    if current_user:
        profile, _ = UserProfile.objects.get_or_create(user=current_user)
        tier_discount = profile.tier_discount
        
    total_discount_percent = discount + tier_discount
    if total_discount_percent > 100:
        total_discount_percent = 100

    new_order = Order.objects.create(
        user=current_user,
        customer_name=data.get("customer_name", "Khách hàng"),
        email=data.get("email", ""),
        address=data.get("address", ""),
        total_price=0,
        status='pending',
        is_paid=False # Đơn hàng chờ chuyển khoản
    )

    total = 0
    for item in cart_items:
        OrderItem.objects.create(
            order=new_order, product=item.product,
            seller=item.product.seller,
            quantity=item.quantity, price=item.product.price
        )
        total += item.product.price * item.quantity
        # Trừ tồn kho
        item.product.stock = max(0, item.product.stock - item.quantity)
        item.product.save()

    if total_discount_percent:
        total = int(total * (1 - total_discount_percent / 100))

    new_order.total_price = total
    new_order.save()

    if new_order.email:
        try:
            from django.core.mail import EmailMultiAlternatives
            subject = f'Xác nhận đơn hàng #{new_order.id} - ToolShop'
            text_body = (
                f'Chào {new_order.customer_name},\n\n'
                f'Đơn hàng #{new_order.id} trị giá {total:,.0f} VNĐ đã được tiếp nhận!\n'
                f'Địa chỉ giao hàng: {new_order.address}\n\n'
                f'Cảm ơn bạn đã mua sắm tại ToolShop!'
            )
            html_body = f"""
            <div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;padding:20px;">
              <div style="background:linear-gradient(135deg,#6366f1,#ec489a);padding:24px;border-radius:12px 12px 0 0;text-align:center;">
                <h1 style="color:white;margin:0;font-size:1.6rem;">✨ ToolShop</h1>
                <p style="color:rgba(255,255,255,0.9);margin:8px 0 0;">Xác nhận đơn hàng thành công!</p>
              </div>
              <div style="background:#f8fafc;padding:24px;border-radius:0 0 12px 12px;border:1px solid #e2e8f0;">
                <h2 style="color:#0f172a;margin:0 0 16px;">Xin chào {new_order.customer_name}! 👋</h2>
                <p style="color:#475569;">Chúng tôi đã nhận được đơn hàng của bạn và đang xử lý.</p>
                <div style="background:white;border-radius:8px;padding:16px;margin:16px 0;border-left:4px solid #6366f1;">
                  <p style="margin:0;"><strong>Mã đơn hàng:</strong> <span style="color:#6366f1;font-weight:700;">#{new_order.id}</span></p>
                  <p style="margin:8px 0 0;"><strong>Tổng tiền:</strong> <span style="color:#ec489a;font-weight:700;">{total:,.0f} VNĐ</span></p>
                  <p style="margin:8px 0 0;"><strong>Địa chỉ:</strong> {new_order.address}</p>
                </div>
                <p style="color:#94a3b8;font-size:0.85rem;">Cảm ơn bạn đã tin tưởng ToolShop! 💖</p>
              </div>
            </div>
            """
            msg = EmailMultiAlternatives(
                subject, text_body,
                settings.EMAIL_HOST_USER, [new_order.email]
            )
            msg.attach_alternative(html_body, 'text/html')
            msg.send(fail_silently=False)
            logger.info(f'Email sent to {new_order.email} for order #{new_order.id}')
        except Exception as e:
            print(f'EMAIL ERROR: {e}')
            logger.error(f'Failed to send email for order #{new_order.id}: {e}')

    cart_items.delete()
    return Response({"message": "Thanh toán thành công!", "order_id": new_order.id, "total_price": total})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_staff_list(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    staff_users = User.objects.filter(is_staff=True).exclude(id=request.user.id)
    data = []
    for u in staff_users:
        data.append({
            "id": u.id,
            "username": u.username,
            "email": u.email,
            "role": "Super Admin" if u.is_superuser else "Nhân viên",
            "created": u.date_joined.strftime('%d/%m/%Y') if u.date_joined else ""
        })
    return Response(data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def admin_create_staff(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    
    username = request.data.get('username', '').strip()
    email = request.data.get('email', '').strip()
    password = request.data.get('password', '').strip()
    role = request.data.get('role', 'Nhân viên')
    
    if not username or not email or not password:
        return Response({"error": "Vui lòng nhập đầy đủ thông tin"}, status=400)
        
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username đã tồn tại"}, status=400)
        
    user = User.objects.create_user(username=username, email=email, password=password)
    user.is_staff = True
    if role == 'Quản trị viên':
        user.is_superuser = True
    user.save()
    
    return Response({"message": "Tạo nhân viên thành công"})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def admin_delete_staff(request, staff_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
        
    try:
        user = User.objects.get(id=staff_id, is_staff=True)
        if user.is_superuser and not request.user.is_superuser:
            return Response({"error": "Bạn không thể xóa Super Admin"}, status=403)
        user.delete()
        return Response({"message": "Xóa nhân viên thành công"})
    except User.DoesNotExist:
        return Response({"error": "Không tìm thấy nhân viên"}, status=404)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_orders(request):
    orders = Order.objects.filter(user=request.user).prefetch_related('items__product').order_by('-created_at')
    return Response(OrderSerializer(orders, many=True).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def order_detail(request, order_id):
    try:
        order = Order.objects.prefetch_related('items__product').get(id=order_id, user=request.user)
        return Response(OrderSerializer(order).data)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)




# ==================== COUPON CHECK (PUBLIC) ====================
@api_view(['POST'])
@permission_classes([AllowAny])
def check_coupon(request):
    code = request.data.get('code', '').strip().upper()
    if not code:
        return Response({"valid": False, "error": "Vui lòng nhập mã"}, status=400)
    try:
        from django.utils import timezone
        coupon = Coupon.objects.get(code=code, is_active=True)
        # Kiểm tra hết hạn
        if coupon.expires_at and coupon.expires_at < timezone.now():
            return Response({"valid": False, "error": "Mã đã hết hạn"}, status=400)
        # Kiểm tra số lần dùng
        if coupon.used_count >= coupon.max_uses:
            return Response({"valid": False, "error": "Mã đã hết lượt sử dụng"}, status=400)
        return Response({
            "valid": True,
            "discount_percent": coupon.discount_percent,
            "message": f"Giảm {coupon.discount_percent}% cho đơn hàng!"
        })
    except Coupon.DoesNotExist:
        return Response({"valid": False, "error": "Mã không tồn tại hoặc không hợp lệ"}, status=400)

# ==================== ADMIN APIs ====================

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_dashboard(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)

    now = timezone.now()
    today = now.date()
    week_ago = now - timedelta(days=7)
    month_ago = now - timedelta(days=30)

    total_revenue = Order.objects.filter(is_paid=True).aggregate(total=Sum('total_price'))['total'] or 0
    today_revenue = Order.objects.filter(is_paid=True, created_at__date=today).aggregate(total=Sum('total_price'))['total'] or 0
    week_revenue = Order.objects.filter(is_paid=True, created_at__gte=week_ago).aggregate(total=Sum('total_price'))['total'] or 0
    month_revenue = Order.objects.filter(is_paid=True, created_at__gte=month_ago).aggregate(total=Sum('total_price'))['total'] or 0

    return Response({
        "stats": {
            "total_orders": Order.objects.count(),
            "pending_orders": Order.objects.filter(status='pending').count(),
            "total_users": User.objects.filter(is_staff=False).count(),
            "total_products": Product.objects.count(),
            "low_stock_products": Product.objects.filter(stock__lte=10).count(),
            "banned_users": BannedUser.objects.count(),
            "hidden_reviews": Review.objects.filter(is_hidden=True).count(),
            "active_coupons": Coupon.objects.filter(is_active=True).count(),
        },
        "revenue": {
            "total": float(total_revenue),
            "today": float(today_revenue),
            "week": float(week_revenue),
            "month": float(month_revenue),
        },
        "recent_orders": OrderSerializer(
            Order.objects.order_by('-created_at')[:5], many=True
        ).data,
    })


# --- Quản lý đơn hàng ---
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_orders(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    status_filter = request.query_params.get('status')
    qs = Order.objects.prefetch_related('items__product').order_by('-created_at')
    if status_filter:
        qs = qs.filter(status=status_filter)
    return Response(OrderSerializer(qs, many=True).data)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def admin_update_order(request, order_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        order = Order.objects.get(id=order_id)
        if 'status' in request.data:
            new_status = request.data['status']
            allowed_transitions = {
                'pending': ['pending', 'confirmed', 'cancelled'],
                'confirmed': ['confirmed', 'shipping', 'cancelled'],
                'shipping': ['shipping', 'delivered', 'cancelled'],
                'delivered': ['delivered'],
                'cancelled': ['cancelled']
            }
            if new_status not in allowed_transitions.get(order.status, []):
                return Response({"error": f"Không thể chuyển từ {order.status} sang {new_status}"}, status=400)
            order.status = new_status
        if 'is_paid' in request.data:
            was_paid = order.is_paid
            order.is_paid = request.data['is_paid']
            
            # Nếu đơn hàng vừa được đánh dấu là đã thanh toán, cộng điểm và lượt quay
            if not was_paid and order.is_paid and order.user:
                profile, _ = UserProfile.objects.get_or_create(user=order.user)
                old_total = profile.total_spent
                new_total = old_total + order.total_price
                
                tickets_earned = (new_total // 100000) - (old_total // 100000)
                profile.total_spent = new_total
                profile.points += order.total_price // 100
                if tickets_earned > 0:
                    profile.spin_tickets += tickets_earned
                profile.save()
        if 'note' in request.data:
            order.note = request.data['note']
        order.save()

        # Gửi mail thông báo nếu có email
        if order.email and 'status' in request.data:
            status_labels = {
                'confirmed': 'Đã xác nhận', 'shipping': 'Đang giao hàng',
                'delivered': 'Đã giao thành công', 'cancelled': 'Đã hủy'
            }
            label = status_labels.get(order.status, order.status)
            try:
                send_mail(
                    f'Cập nhật đơn hàng #{order.id} - ToolShop',
                    f'Chào {order.customer_name},\n\nĐơn hàng #{order.id} của bạn đã được cập nhật: {label}\n\nCảm ơn bạn đã mua sắm!',
                    'noreply@toolshop.com',
                    [order.email],
                    fail_silently=True,
                )
            except Exception:
                pass

        return Response(OrderSerializer(order).data)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)


# --- Quản lý sản phẩm ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def admin_products(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    if request.method == 'GET':
        products = Product.objects.all().order_by('-id')
        return Response(ProductSerializer(products, many=True).data)
    elif request.method == 'POST':
        # Nhận multipart/form-data (kèm file ảnh)
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(['GET', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def admin_product_detail(request, product_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)

    if request.method == 'GET':
        return Response(ProductSerializer(product).data)
    elif request.method == 'PATCH':
        # Dùng request.data để nhận cả JSON lẫn multipart (kèm ảnh)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    elif request.method == 'DELETE':
        product.delete()
        return Response(status=204)


# --- Quản lý người dùng ---
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_users(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    users = User.objects.filter(is_superuser=False).order_by('-date_joined')
    return Response(UserSerializer(users, many=True).data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def admin_ban_user(request, user_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        user = User.objects.get(id=user_id)
        reason = request.data.get('reason', 'Vi phạm quy định')
        ban, created = BannedUser.objects.get_or_create(
            user=user,
            defaults={'reason': reason, 'banned_by': request.user}
        )
        if not created:
            ban.reason = reason
            ban.save()
        user.is_active = False
        user.save()
        return Response({"message": f"Đã ban user {user.username}"})
    except User.DoesNotExist:
        return Response({"error": "Không tìm thấy user"}, status=404)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def admin_unban_user(request, user_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        user = User.objects.get(id=user_id)
        BannedUser.objects.filter(user=user).delete()
        user.is_active = True
        user.save()
        return Response({"message": f"Đã unban user {user.username}"})
    except User.DoesNotExist:
        return Response({"error": "Không tìm thấy user"}, status=404)


# --- Quản lý đánh giá ---
@api_view(['GET'])
@permission_classes([AllowAny])
def public_reviews(request, product_id):
    reviews = Review.objects.filter(product_id=product_id, is_hidden=False).select_related('user').order_by('-created_at')
    return Response(ReviewSerializer(reviews, many=True).data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_review(request):
    product_id = request.data.get('product_id')
    rating = request.data.get('rating', 5)
    comment = request.data.get('comment', '').strip()

    if not product_id or not comment:
        return Response({"error": "Vui lòng cung cấp sản phẩm và nội dung đánh giá"}, status=400)

    try:
        product = Product.objects.get(id=product_id)
        review = Review.objects.create(
            user=request.user,
            product=product,
            rating=rating,
            comment=comment
        )
        return Response(ReviewSerializer(review).data, status=201)
    except Product.DoesNotExist:
        return Response({"error": "Sản phẩm không tồn tại"}, status=404)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_reviews(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    reviews = Review.objects.select_related('user', 'product').order_by('-created_at')
    return Response(ReviewSerializer(reviews, many=True).data)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def admin_toggle_review(request, review_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        review = Review.objects.get(id=review_id)
        review.is_hidden = not review.is_hidden
        review.save()
        return Response({"message": "Đã ẩn đánh giá" if review.is_hidden else "Đã hiện đánh giá", "is_hidden": review.is_hidden})
    except Review.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def admin_delete_review(request, review_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        Review.objects.get(id=review_id).delete()
        return Response(status=204)
    except Review.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)


# --- Quản lý mã giảm giá ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def admin_coupons(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    if request.method == 'GET':
        coupons = Coupon.objects.select_related('assigned_user').order_by('-created_at')
        return Response(CouponSerializer(coupons, many=True).data)
    elif request.method == 'POST':
        serializer = CouponSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)


@api_view(['PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def admin_coupon_detail(request, coupon_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        coupon = Coupon.objects.get(id=coupon_id)
    except Coupon.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)

    if request.method == 'PATCH':
        serializer = CouponSerializer(coupon, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    elif request.method == 'DELETE':
        coupon.delete()
        return Response(status=204)

# --- Quản lý người bán ---
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_sellers(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    sellers = SellerProfile.objects.select_related('user').order_by('-created_at')
    data = []
    for s in sellers:
        data.append({
            "id": s.id,
            "username": s.user.username,
            "store_name": s.store_name,
            "phone": s.phone,
            "address": s.address,
            "is_approved": s.is_approved,
            "created_at": s.created_at.strftime('%d/%m/%Y'),
        })
    return Response(data)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def admin_approve_seller(request, seller_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        seller = SellerProfile.objects.get(id=seller_id)
        if 'is_approved' in request.data:
            seller.is_approved = request.data['is_approved']
            seller.save()
        return Response({
            "id": seller.id,
            "is_approved": seller.is_approved,
            "message": "Duyệt shop thành công" if seller.is_approved else "Đã huỷ duyệt shop"
        })
    except SellerProfile.DoesNotExist:
        return Response({"error": "Không tìm thấy người bán"}, status=404)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_chat_list(request):
    if not is_admin(request.user):
        return Response(status=403)
    sellers = SellerProfile.objects.all()
    data = []
    for s in sellers:
        last_msg = s.messages.order_by('-created_at').first()
        unread_count = s.messages.filter(sender_is_admin=False, is_read=False).count()
        if last_msg or unread_count > 0:
            data.append({
                "seller_id": s.id,
                "store_name": s.store_name,
                "last_message": last_msg.message if last_msg else "",
                "last_message_time": last_msg.created_at.strftime('%H:%M %d/%m') if last_msg else "",
                "unread_count": unread_count
            })
    return Response(sorted(data, key=lambda x: x['unread_count'], reverse=True))

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def admin_chat_detail(request, seller_id):
    if not is_admin(request.user):
        return Response(status=403)
    from django.shortcuts import get_object_or_404
    seller = get_object_or_404(SellerProfile, id=seller_id)
    if request.method == 'GET':
        seller.messages.filter(sender_is_admin=False, is_read=False).update(is_read=True)
        msgs = seller.messages.order_by('created_at')
        return Response([{
            "id": m.id, "message": m.message, "is_admin": m.sender_is_admin, "time": m.created_at.strftime('%H:%M %d/%m')
        } for m in msgs])
    elif request.method == 'POST':
        msg = request.data.get('message', '').strip()
        if msg:
            m = ChatMessage.objects.create(seller=seller, sender_is_admin=True, message=msg)
            return Response({"id": m.id, "message": m.message, "is_admin": True, "time": m.created_at.strftime('%H:%M %d/%m')})
        return Response({"error": "Empty"}, status=400)

# ==================== LOYALTY & REWARDS APIs ====================
import random

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    return Response({
        "username": request.user.username,
        "email": request.user.email,
        "tier": profile.tier,
        "tier_discount": profile.tier_discount,
        "total_spent": profile.total_spent,
        "points": profile.points,
        "spin_tickets": profile.spin_tickets,
        "avatar": request.build_absolute_uri(profile.avatar.url) if profile.avatar else None,
        "default_address": profile.default_address
    })

@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    
    # Handle avatar upload
    if 'avatar' in request.FILES:
        profile.avatar = request.FILES['avatar']
    
    # Handle address update
    if 'default_address' in request.data:
        profile.default_address = request.data['default_address']
        
    profile.save()
    
    return Response({
        "message": "Cập nhật thành công",
        "avatar": request.build_absolute_uri(profile.avatar.url) if profile.avatar else None,
        "default_address": profile.default_address
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def spin_wheel(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.spin_tickets <= 0:
        return Response({"error": "Bạn đã hết lượt quay!"}, status=400)
    
    grand_prize_choice = request.data.get('grand_prize_choice')
    
    prizes = list(SpinPrize.objects.filter(target_tier__in=['all', profile.tier]))
    if not prizes:
        return Response({"error": "Vòng quay chưa được cấu hình!"}, status=400)
    
    # Calculate weights based on probability
    weights = [p.probability for p in prizes]
    chosen_prize = random.choices(prizes, weights=weights, k=1)[0]
    
    prize_name = chosen_prize.name
    if chosen_prize.prize_type == 'grand' and grand_prize_choice and profile.tier == 'bachkim':
        prize_name = grand_prize_choice

    profile.spin_tickets -= 1
    
    # Process reward
    if chosen_prize.prize_type == 'ticket':
        profile.spin_tickets += 1
    elif chosen_prize.prize_type == 'points':
        profile.points += chosen_prize.points_reward
    elif chosen_prize.prize_type == 'product' and chosen_prize.product:
        # Tạo đơn hàng 0Đ
        order = Order.objects.create(
            user=request.user, customer_name=request.user.username,
            email=request.user.email, address="Nhận tại cửa hàng (Quà vòng quay)",
            total_price=0, is_paid=True, status='pending',
            note=f"Trúng thưởng vòng quay: {prize_name}"
        )
        OrderItem.objects.create(order=order, product=chosen_prize.product, quantity=1, price=0)
    elif chosen_prize.prize_type == 'grand':
        # Admin handle manually
        order = Order.objects.create(
            user=request.user, customer_name=request.user.username,
            email=request.user.email, address="Nhận tại cửa hàng (Quà đặc biệt)",
            total_price=0, is_paid=True, status='pending',
            note=f"Trúng giải ĐẶC BIỆT: {prize_name}"
        )
        
    profile.save()
    SpinHistory.objects.create(user=request.user, prize_name=prize_name)
    
    return Response({
        "message": f"Bạn đã quay vào: {prize_name}",
        "prize_id": chosen_prize.id,
        "prize_type": chosen_prize.prize_type,
        "remaining_tickets": profile.spin_tickets
    })

@api_view(['GET'])
@permission_classes([AllowAny])
def public_spin_prizes(request):
    tier = 'all'
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        tier = profile.tier

    prizes = SpinPrize.objects.filter(target_tier__in=['all', tier]).order_by('id')
    data = []
    for p in prizes:
        data.append({
            "id": p.id,
            "name": p.name,
            "prize_type": p.prize_type,
            "target_tier": p.target_tier
        })
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_coupons(request):
    coupons = Coupon.objects.filter(assigned_user=request.user).order_by('-id')
    data = []
    for c in coupons:
        data.append({
            "code": c.code,
            "discount_percent": c.discount_percent,
            "max_uses": c.max_uses,
            "used_count": c.used_count,
            "is_active": c.is_active,
            "created_at": c.created_at.strftime('%d/%m/%Y %H:%M') if c.created_at else ''
        })
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_spin_history(request):
    history = SpinHistory.objects.filter(user=request.user).order_by('-id')[:30]
    data = []
    for h in history:
        data.append({
            "prize_name": h.prize_name,
            "created_at": h.created_at.strftime('%d/%m/%Y %H:%M')
        })
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_spin_history(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    history = SpinHistory.objects.all().order_by('-id')[:100]
    data = []
    for h in history:
        data.append({
            "id": h.id,
            "username": h.user.username,
            "prize_name": h.prize_name,
            "created_at": h.created_at.strftime('%d/%m/%Y %H:%M')
        })
    return Response(data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_spin_prizes(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    prizes = SpinPrize.objects.all()
    data = []
    for p in prizes:
        data.append({
            "id": p.id,
            "name": p.name,
            "prize_type": p.prize_type,
            "probability": p.probability,
            "points_reward": p.points_reward
        })
    return Response(data)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def admin_update_spin_prize(request, prize_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        prize = SpinPrize.objects.get(id=prize_id)
    except SpinPrize.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)
    if 'probability' in request.data:
        prize.probability = float(request.data['probability'])
    if 'name' in request.data:
        prize.name = request.data['name']
    if 'points_reward' in request.data:
        prize.points_reward = int(request.data['points_reward'])
    prize.save()
    return Response({"message": f"Đã cập nhật {prize.name}"})

@api_view(['GET'])
@permission_classes([AllowAny])
def redeem_list(request):
    items = RedeemItem.objects.filter(is_active=True)
    data = []
    for item in items:
        data.append({
            "id": item.id,
            "name": item.name,
            "points_required": item.points_required,
            "item_type": item.item_type,
            "min_tier": item.min_tier,
            "coupon_discount": item.coupon_discount,
            "product_name": item.product.name if item.product else None
        })
    return Response(data)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def redeem_item_api(request, item_id):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    try:
        item = RedeemItem.objects.get(id=item_id, is_active=True)
    except RedeemItem.DoesNotExist:
        return Response({"error": "Vật phẩm không tồn tại!"}, status=404)
        
    # Check points
    if profile.points < item.points_required:
        return Response({"error": "Không đủ điểm thưởng!"}, status=400)
        
    # Check tier hierarchy (simple check)
    tiers = ['Mới lập', 'Đồng', 'Bạc', 'Vàng', 'Bạch Kim']
    try:
        user_tier_idx = tiers.index(profile.tier)
        item_tier_idx = tiers.index(item.min_tier)
        if user_tier_idx < item_tier_idx:
            return Response({"error": f"Yêu cầu hạng {item.min_tier} trở lên!"}, status=400)
    except ValueError:
        pass
        
    profile.points -= item.points_required
    
    # Give item
    if item.item_type == 'coupon':
        code = f"REWARD{request.user.id}{random.randint(1000,9999)}"
        Coupon.objects.create(
            code=code, discount_percent=item.coupon_discount or 10,
            max_uses=1, assigned_user=request.user
        )
        profile.save()
        return Response({"message": f"Đổi thành công! Mã của bạn là: {code}"})
    elif item.item_type == 'product' and item.product:
        order = Order.objects.create(
            user=request.user, customer_name=request.user.username,
            total_price=0, is_paid=True, status='pending',
            note=f"Đổi điểm nhận quà: {item.name}"
        )
        OrderItem.objects.create(order=order, product=item.product, quantity=1, price=0)
        profile.save()
        return Response({"message": f"Đổi thành công! Đơn hàng {item.name} 0Đ đã được tạo."})
        
    profile.save()
    return Response({"error": "Lỗi hệ thống!"}, status=500)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def admin_give_tickets(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    tickets = int(request.data.get('tickets', 1))
    mode = request.data.get('mode', 'all')  # all, user, tier
    target = request.data.get('target', '')
    reason = request.data.get('reason', '')
    
    count = 0
    
    if mode == 'user':
        # Give to a specific user by username
        try:
            user = User.objects.get(username=target)
            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.spin_tickets += tickets
            profile.save()
            count = 1
        except User.DoesNotExist:
            return Response({"error": f"Không tìm thấy user: {target}"}, status=404)
    elif mode == 'tier':
        # Give to all users of a specific tier
        tiers_map = {
            'new': (0, 0),
            'dong': (1, 99999),
            'bac': (100000, 999999),
            'vang': (1000000, 9999999),
            'bachkim': (10000000, 999999999999),
        }
        if target in tiers_map:
            low, high = tiers_map[target]
            if target == 'new':
                profiles = UserProfile.objects.filter(total_spent=0)
            else:
                profiles = UserProfile.objects.filter(total_spent__gte=low, total_spent__lte=high)
            for p in profiles:
                p.spin_tickets += tickets
                p.save()
                count += 1
        else:
            return Response({"error": f"Hạng không hợp lệ: {target}"}, status=400)
    else:
        # Give to ALL
        profiles = UserProfile.objects.all()
        for p in profiles:
            p.spin_tickets += tickets
            p.save()
            count += 1
        # Create profile for users who don't have one
        users_without_profile = User.objects.filter(profile__isnull=True)
        for u in users_without_profile:
            UserProfile.objects.create(user=u, spin_tickets=tickets)
            count += 1
    
    return Response({"message": f"Đã phát {tickets} lượt quay cho {count} người dùng.{(' Lý do: ' + reason) if reason else ''}"})

# ==================== PROMOTIONS ====================
@api_view(['GET'])
@permission_classes([AllowAny])
def public_promotions(request):
    now = timezone.now()
    promos = Promotion.objects.filter(
        Q(start_date__isnull=True) | Q(start_date__lte=now),
        Q(end_date__isnull=True) | Q(end_date__gte=now)
    ).order_by('-created_at')
    
    data = [{
        "id": p.id,
        "title": p.title,
        "content": p.content,
        "type": p.promo_type
    } for p in promos]
    return Response(data)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def admin_promotions(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
        
    if request.method == 'GET':
        promos = Promotion.objects.all().order_by('-created_at')
        data = [{
            "id": p.id,
            "title": p.title,
            "content": p.content,
            "start": p.start_date.isoformat() if p.start_date else None,
            "end": p.end_date.isoformat() if p.end_date else None,
            "type": p.promo_type,
            "created_at": p.created_at.isoformat()
        } for p in promos]
        return Response(data)
        
    elif request.method == 'POST':
        title = request.data.get('title', '').strip()
        content = request.data.get('content', '').strip()
        start = request.data.get('start')
        end = request.data.get('end')
        promo_type = request.data.get('type', 'event')
        
        if not title:
            return Response({"error": "Vui lòng nhập tiêu đề"}, status=400)
            
        Promotion.objects.create(
            title=title,
            content=content,
            start_date=start if start else None,
            end_date=end if end else None,
            promo_type=promo_type
        )
        return Response({"message": "Đã tạo thông báo"})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def admin_delete_promotion(request, promo_id):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)
    try:
        Promotion.objects.get(id=promo_id).delete()
        return Response({"message": "Đã xóa"})
    except Promotion.DoesNotExist:
        return Response({"error": "Không tìm thấy"}, status=404)


# ==================== SHOP SETTINGS ====================
@api_view(['GET'])
@permission_classes([AllowAny])
def public_shop_config(request):
    """Trả về thông tin shop để hiển thị trên frontend."""
    cfg, _ = ShopConfig.objects.get_or_create(id=1)
    return Response({
        "shop_name": cfg.shop_name,
        "hotline": cfg.hotline,
        "email": cfg.email,
        "address": cfg.address,
        "slogan": cfg.slogan,
        "website": cfg.website,
        "facebook": cfg.facebook,
        "zalo": cfg.zalo,
    })


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def admin_shop_config(request):
    if not is_admin(request.user):
        return Response({"error": "Không có quyền"}, status=403)

    cfg, _ = ShopConfig.objects.get_or_create(id=1)

    if request.method == 'GET':
        return Response({
            "shop_name": cfg.shop_name,
            "hotline": cfg.hotline,
            "email": cfg.email,
            "address": cfg.address,
            "slogan": cfg.slogan,
            "website": cfg.website,
            "facebook": cfg.facebook,
            "zalo": cfg.zalo,
            "email_from": cfg.email_from,
            "email_display_name": cfg.email_display_name,
            "email_subject": cfg.email_subject,
            "email_template": cfg.email_template,
        })

    # POST – save settings
    fields = ['shop_name','hotline','email','address','slogan','website',
              'facebook','zalo','email_from','email_display_name','email_subject','email_template']
    for field in fields:
        if field in request.data:
            setattr(cfg, field, request.data[field])
    cfg.save()
    return Response({"message": "Đã lưu cấu hình shop!"})

# ==================== USER ORDER ACTIONS ====================
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def user_cancel_order(request, order_id):
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        if order.status == 'pending':
            order.status = 'cancelled'
            order.save()
            return Response({"message": "Đã hủy đơn hàng"})
        else:
            return Response({"error": "Không thể hủy đơn hàng ở trạng thái này"}, status=400)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def user_receive_order(request, order_id):
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        if order.status == 'shipping':
            order.status = 'delivered'
            order.save()
            return Response({"message": "Đã xác nhận nhận hàng"})
        else:
            return Response({"error": "Không thể xác nhận ở trạng thái này"}, status=400)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def user_return_order(request, order_id):
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        if order.status == 'delivered':
            order.note = order.note + " | KHÁCH YÊU CẦU TRẢ HÀNG" if order.note else "KHÁCH YÊU CẦU TRẢ HÀNG"
            order.save()
            return Response({"message": "Đã gửi yêu cầu trả hàng"})
        else:
            return Response({"error": "Đơn hàng chưa được giao hoặc không hợp lệ để trả"}, status=400)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def user_delete_order(request, order_id):
    try:
        order = Order.objects.get(id=order_id, user=request.user)
        if order.status in ['cancelled', 'delivered']:
            order.user = None
            order.save()
            return Response({"message": "Đã xóa đơn hàng khỏi lịch sử"})
        elif order.total_price == 0:
             # Cho phép xóa luôn quà tặng 0đ (nếu khách không muốn thấy)
             order.user = None
             order.save()
             return Response({"message": "Đã xóa đơn hàng khỏi lịch sử"})
        else:
            return Response({"error": "Chỉ có thể xóa đơn hàng đã hoàn thành hoặc đã hủy"}, status=400)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)

