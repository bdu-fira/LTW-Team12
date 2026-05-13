import os

filepath = r"c:\Users\Hieu\Downloads\WEB b2\shop\views.py"

with open(filepath, 'a', encoding='utf-8') as f:
    f.write('''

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
        "spin_tickets": profile.spin_tickets
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def spin_wheel(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if profile.spin_tickets <= 0:
        return Response({"error": "Bạn đã hết lượt quay!"}, status=400)
    
    prizes = list(SpinPrize.objects.all())
    if not prizes:
        return Response({"error": "Vòng quay chưa được cấu hình!"}, status=400)
    
    # Calculate weights based on probability
    weights = [p.probability for p in prizes]
    chosen_prize = random.choices(prizes, weights=weights, k=1)[0]
    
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
            total_price=0, is_paid=True, status='pending',
            note=f"Trúng thưởng vòng quay: {chosen_prize.name}"
        )
        OrderItem.objects.create(order=order, product=chosen_prize.product, quantity=1, price=0)
    elif chosen_prize.prize_type == 'grand':
        # Admin handle manually
        order = Order.objects.create(
            user=request.user, customer_name=request.user.username,
            total_price=0, is_paid=True, status='pending',
            note=f"Trúng giải ĐẶC BIỆT: {chosen_prize.name}"
        )
        
    profile.save()
    
    return Response({
        "message": f"Bạn đã quay vào: {chosen_prize.name}",
        "prize_id": chosen_prize.id,
        "prize_type": chosen_prize.prize_type,
        "remaining_tickets": profile.spin_tickets
    })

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
    profiles = UserProfile.objects.all()
    count = 0
    for p in profiles:
        p.spin_tickets += tickets
        p.save()
        count += 1
    # also create profile for users who don't have one
    users_without_profile = User.objects.filter(profile__isnull=True)
    for u in users_without_profile:
        p = UserProfile.objects.create(user=u, spin_tickets=tickets)
        count += 1
    return Response({"message": f"Đã phát {tickets} lượt quay cho {count} người dùng."})
''')

print("Loyalty APIs appended successfully")
