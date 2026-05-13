import os

code = '''
@admin.register(SpinHistory)
class SpinHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'prize_name', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'prize_name')
'''

with open(r'c:\Users\Hieu\Downloads\WEB b2\shop\admin.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Make sure to import SpinHistory
content = content.replace('from .models import UserProfile, SpinPrize, RedeemItem', 'from .models import UserProfile, SpinPrize, RedeemItem, SpinHistory')
content += code

with open(r'c:\Users\Hieu\Downloads\WEB b2\shop\admin.py', 'w', encoding='utf-8') as f:
    f.write(content)
