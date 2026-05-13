from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Q
from django.utils import timezone
from datetime import timedelta
from .models import SellerProfile, Product, OrderItem, Review, SellerCoupon, ChatMessage

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def register_seller(request):
    user = request.user
    if hasattr(user, 'seller_profile'):
        return Response({"error": "Bạn đã là người bán!"}, status=400)
    
    store_name = request.data.get('store_name', '').strip()
    if not store_name:
        return Response({"error": "Vui lòng nhập tên shop"}, status=400)
        
    # Check if store name exists
    if SellerProfile.objects.filter(store_name__iexact=store_name).exists():
        return Response({"error": "Tên shop đã tồn tại"}, status=400)
        
    seller = SellerProfile.objects.create(
        user=user,
        store_name=store_name,
        phone=request.data.get('phone', ''),
        address=request.data.get('address', ''),
        description=request.data.get('description', '')
    )
    
    return Response({
        "message": "Đăng ký bán hàng thành công! Đang chờ duyệt.",
        "seller_id": seller.id
    }, status=201)

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def seller_profile(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    if request.method == 'GET':
        return Response({
            "id": seller.id,
            "store_name": seller.store_name,
            "description": seller.description,
            "phone": seller.phone,
            "address": seller.address,
            "policies": seller.policies,
            "is_approved": seller.is_approved,
            "logo": request.build_absolute_uri(seller.logo.url) if seller.logo else None,
            "created_at": seller.created_at
        })
        
    elif request.method == 'PUT':
        if 'store_name' in request.data:
            seller.store_name = request.data['store_name']
        if 'description' in request.data:
            seller.description = request.data['description']
        if 'phone' in request.data:
            seller.phone = request.data['phone']
        if 'address' in request.data:
            seller.address = request.data['address']
        if 'policies' in request.data:
            seller.policies = request.data['policies']
        if 'logo' in request.FILES:
            seller.logo = request.FILES['logo']
            
        seller.save()
        return Response({"message": "Cập nhật hồ sơ thành công"})

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def seller_products(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    if not seller.is_approved:
        return Response({"error": "Tài khoản của bạn chưa được duyệt"}, status=403)

    if request.method == 'GET':
        products = Product.objects.filter(seller=seller).order_by('-id')
        data = []
        for p in products:
            data.append({
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "stock": p.stock,
                "category": p.category,
                "is_active": p.is_active,
                "image": request.build_absolute_uri(p.image.url) if p.image else None,
            })
        return Response(data)
        
    elif request.method == 'POST':
        name = request.data.get('name')
        price = request.data.get('price')
        stock = request.data.get('stock')
        category = request.data.get('category', '')
        description = request.data.get('description', '')
        
        if not name or not price or not stock:
            return Response({"error": "Vui lòng nhập tên, giá và số lượng kho"}, status=400)
            
        product = Product.objects.create(
            name=name, price=price, stock=stock,
            category=category, description=description,
            seller=seller
        )
        if 'image' in request.FILES:
            product.image = request.FILES['image']
            product.save()
            
        return Response({
            "message": "Đã tạo sản phẩm",
            "id": product.id
        }, status=201)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def seller_product_detail(request, product_id):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    try:
        product = Product.objects.get(id=product_id, seller=seller)
    except Product.DoesNotExist:
        return Response({"error": "Sản phẩm không tồn tại"}, status=404)
        
    if request.method == 'GET':
        return Response({
            "id": product.id,
            "name": product.name,
            "price": product.price,
            "stock": product.stock,
            "category": product.category,
            "description": product.description,
            "is_active": product.is_active,
            "image": request.build_absolute_uri(product.image.url) if product.image else None,
        })
        
    elif request.method == 'PUT':
        if 'name' in request.data:
            product.name = request.data['name']
        if 'price' in request.data:
            product.price = int(request.data['price'])
        if 'stock' in request.data:
            # simple inventory tracking could be added here
            product.stock = int(request.data['stock'])
        if 'category' in request.data:
            product.category = request.data['category']
        if 'description' in request.data:
            product.description = request.data['description']
        if 'is_active' in request.data:
            product.is_active = request.data['is_active'].lower() == 'true' if isinstance(request.data['is_active'], str) else request.data['is_active']
            
        if 'image' in request.FILES:
            product.image = request.FILES['image']
            
        product.save()
        return Response({"message": "Cập nhật sản phẩm thành công"})
        
    elif request.method == 'DELETE':
        product.delete()
        return Response({"message": "Đã xóa sản phẩm"})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def seller_orders(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    if not seller.is_approved:
        return Response({"error": "Tài khoản của bạn chưa được duyệt"}, status=403)

    # Get OrderItems that belong to this seller
    order_items = OrderItem.objects.filter(seller=seller).select_related('order', 'product').order_by('-order__created_at')
    
    # Group by order
    orders_dict = {}
    for item in order_items:
        order = item.order
        if order.id not in orders_dict:
            orders_dict[order.id] = {
                "id": order.id,
                "customer_name": order.customer_name,
                "address": order.address,
                "created_at": order.created_at,
                "status": order.status,
                "is_paid": order.is_paid,
                "total_seller_revenue": 0,
                "items": []
            }
        
        item_total = item.price * item.quantity
        orders_dict[order.id]["total_seller_revenue"] += item_total
        orders_dict[order.id]["items"].append({
            "product_id": item.product.id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "price": item.price,
            "item_total": item_total
        })

    return Response(list(orders_dict.values()))

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def seller_update_order(request, order_id):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)

    has_items = OrderItem.objects.filter(order_id=order_id, seller=seller).exists()
    if not has_items:
        return Response({"error": "Đơn hàng này không thuộc về bạn"}, status=403)
        
    from shop.models import Order
    try:
        order = Order.objects.get(id=order_id)
        if 'status' in request.data:
            order.status = request.data['status']
            order.save()
            return Response({"message": f"Đã cập nhật trạng thái thành {order.status}"})
        return Response({"error": "Không có dữ liệu cập nhật"}, status=400)
    except Order.DoesNotExist:
        return Response({"error": "Không tìm thấy đơn hàng"}, status=404)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def seller_coupons(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)

    if request.method == 'GET':
        coupons = SellerCoupon.objects.filter(seller=seller).order_by('-id')
        data = []
        for c in coupons:
            data.append({
                "id": c.id,
                "code": c.code,
                "discount_percent": c.discount_percent,
                "max_uses": c.max_uses,
                "used_count": c.used_count,
                "min_order_value": c.min_order_value,
                "is_active": c.is_active,
                "expires_at": c.expires_at
            })
        return Response(data)
        
    elif request.method == 'POST':
        code = request.data.get('code', '').strip().upper()
        if not code:
            return Response({"error": "Vui lòng nhập mã giảm giá"}, status=400)
            
        if SellerCoupon.objects.filter(code=code).exists():
            return Response({"error": "Mã này đã tồn tại trong hệ thống"}, status=400)
            
        coupon = SellerCoupon.objects.create(
            seller=seller,
            code=code,
            discount_percent=int(request.data.get('discount_percent', 10)),
            max_uses=int(request.data.get('max_uses', 100)),
            min_order_value=int(request.data.get('min_order_value', 0)),
            expires_at=request.data.get('expires_at')
        )
        return Response({"message": "Tạo mã giảm giá thành công", "id": coupon.id}, status=201)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def seller_delete_coupon(request, coupon_id):
    try:
        seller = request.user.seller_profile
        coupon = SellerCoupon.objects.get(id=coupon_id, seller=seller)
        coupon.delete()
        return Response({"message": "Đã xóa mã giảm giá"})
    except (SellerProfile.DoesNotExist, SellerCoupon.DoesNotExist):
        return Response({"error": "Không tìm thấy mã giảm giá"}, status=404)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def seller_reviews(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    # Get reviews for all products of this seller
    reviews = Review.objects.filter(product__seller=seller).select_related('user', 'product').order_by('-created_at')
    data = []
    for r in reviews:
        data.append({
            "id": r.id,
            "product_name": r.product.name,
            "user_name": r.user.username,
            "rating": r.rating,
            "comment": r.comment,
            "reply": r.reply,
            "created_at": r.created_at
        })
    return Response(data)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def seller_reply_review(request, review_id):
    try:
        seller = request.user.seller_profile
        review = Review.objects.get(id=review_id, product__seller=seller)
        reply = request.data.get('reply', '').strip()
        review.reply = reply
        review.save()
        return Response({"message": "Đã phản hồi đánh giá"})
    except (SellerProfile.DoesNotExist, Review.DoesNotExist):
        return Response({"error": "Không tìm thấy đánh giá"}, status=404)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def seller_dashboard_stats(request):
    try:
        seller = request.user.seller_profile
    except SellerProfile.DoesNotExist:
        return Response({"error": "Bạn chưa đăng ký bán hàng"}, status=403)
        
    if not seller.is_approved:
        return Response({"error": "Tài khoản của bạn chưa được duyệt"}, status=403)

    # Thống kê
    total_products = Product.objects.filter(seller=seller).count()
    
    order_items = OrderItem.objects.filter(seller=seller).select_related('order')
    total_revenue = 0
    total_orders = len(set([item.order_id for item in order_items]))
    pending_orders = len(set([item.order_id for item in order_items if item.order.status == 'pending']))

    for item in order_items:
        if item.order.status != 'cancelled':
            total_revenue += item.price * item.quantity

    return Response({
        "total_products": total_products,
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "pending_orders": pending_orders
    })

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def seller_chat(request):
    try:
        seller = request.user.seller_profile
    except:
        return Response({"error": "Không tìm thấy hồ sơ người bán"}, status=403)
    
    if request.method == 'GET':
        seller.messages.filter(sender_is_admin=True, is_read=False).update(is_read=True)
        msgs = seller.messages.order_by('created_at')
        return Response([{
            "id": m.id, "message": m.message, "is_admin": m.sender_is_admin, "time": m.created_at.strftime('%H:%M %d/%m')
        } for m in msgs])
    
    elif request.method == 'POST':
        msg = request.data.get('message', '').strip()
        if msg:
            m = ChatMessage.objects.create(seller=seller, sender_is_admin=False, message=msg)
            return Response({"id": m.id, "message": m.message, "is_admin": False, "time": m.created_at.strftime('%H:%M %d/%m')})
        return Response({"error": "Empty"}, status=400)
