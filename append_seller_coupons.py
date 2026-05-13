import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\shop\seller_views.py"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_views = """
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
"""

content += new_views
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done seller coupons and reviews")
