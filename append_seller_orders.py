import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\shop\seller_views.py"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_views = """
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

    # A seller can only update the status of the entire order if we are keeping order-level status.
    # Alternatively, we could have item-level status, but since the system currently uses order-level status:
    # We will just let the seller update the main Order status if they have items in it.
    # (In a real massive multi-vendor, status is usually per item or sub-order).
    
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
"""

content += new_views
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done seller orders")
