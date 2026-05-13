import re

filepath = r"c:\Users\Hieu\Downloads\WEB b2\templates\profile.html"
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

match = re.search(r'<title>(.*?)</title>', content)
if match: print("Title:", match.group(1))
