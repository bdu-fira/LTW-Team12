with open('shop/views.py', 'r', encoding='utf-8') as f:
    content = f.read()

old = (
    "@api_view(['GET'])\n"
    "@permission_classes([AllowAny])\n"
    "def public_spin_prizes(request):\n"
    "    prizes = SpinPrize.objects.all().order_by('id')\n"
    "    data = []\n"
    "    for p in prizes:\n"
    "        data.append({\n"
    '            "id": p.id,\n'
    '            "name": p.name,\n'
    '            "prize_type": p.prize_type\n'
    "        })\n"
    "    return Response(data)"
)

new = (
    "@api_view(['GET'])\n"
    "@permission_classes([AllowAny])\n"
    "def public_spin_prizes(request):\n"
    "    tier = 'all'\n"
    "    if request.user.is_authenticated:\n"
    "        profile, _ = UserProfile.objects.get_or_create(user=request.user)\n"
    "        tier = profile.tier\n"
    "\n"
    "    prizes = SpinPrize.objects.filter(target_tier__in=['all', tier]).order_by('id')\n"
    "    data = []\n"
    "    for p in prizes:\n"
    "        data.append({\n"
    '            "id": p.id,\n'
    '            "name": p.name,\n'
    '            "prize_type": p.prize_type,\n'
    '            "target_tier": p.target_tier\n'
    "        })\n"
    "    return Response(data)"
)

if old in content:
    content = content.replace(old, new)
    with open('shop/views.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print("OK: updated public_spin_prizes")
else:
    print("NOT FOUND - old block not matched")
