import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\shop\seller_views.py"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

new_views = """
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
"""

content += new_views
with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Done")
