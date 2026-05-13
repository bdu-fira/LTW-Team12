import os
import re

filepath = r"c:\Users\Hieu\Downloads\WEB b2\templates\redeem.html"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# fix the quotes back to backticks where needed inside script
content = content.replace('className = "toast ', 'className = 	oast ')
content = content.replace(' ? \\'toast-error\\' : \\'toast-success\\'}"', ' ? \\'toast-error\\' : \\'toast-success\\'}')
content = content.replace('innerHTML = "<span>', 'innerHTML = <span>')
content = content.replace('}</span>"', '}</span>')
content = content.replace('fetch("', 'fetch(${API_BASE_URL}')
content = content.replace('id="', 'id=')
content = content.replace('href = "products.html?search="', 'href = products.html?search=')
content = content.replace('innerHTML = "👤  ▼"', 'innerHTML = 👤  ▼')
content = content.replace('fetch("/my-profile/"', 'fetch(${API_BASE_URL}/my-profile/')
content = content.replace('\\'Authorization\\': "Token "', '\\'Authorization\\': Token ')
content = content.replace('fetch("/redeem/"', 'fetch(${API_BASE_URL}/redeem/')
content = content.replace('lockMsg = "⚠️ Yêu cầu Hạng  trở lên"', 'lockMsg = ⚠️ Yêu cầu Hạng  trở lên')
content = content.replace('lockMsg = "⚠️ Còn thiếu  điểm"', 'lockMsg = ⚠️ Còn thiếu  điểm')
content = content.replace('html += "\\n', 'html += \\n')
content = content.replace('\\n                ";\\n', '\\n                ;\\n')
content = content.replace('fetch("/redeem//"', 'fetch(${API_BASE_URL}/redeem//')
content = content.replace('showToast("🎉 ")', 'showToast(🎉 )')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Quotes fixed.")
