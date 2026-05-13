import re, sys
sys.stdout = open('scan_output.txt', 'w', encoding='utf-8')

content = open('templates/admin.html', 'r', encoding='utf-8').read()

print("=== NAV ITEMS ===")
for m in re.finditer(r'class="nav-item[^"]*"[^>]*>.*?</div>', content, re.DOTALL):
    text = re.sub(r'<[^>]+>', '', m.group())[:80].strip()
    print(f"  pos={m.start()} text={text!r}")

print("\n=== SECTION IDs ===")
for m in re.finditer(r'id="([^"]*section[^"]*)"', content, re.IGNORECASE):
    print(f"  {m.group(1)}")

print("\n=== review references ===")
for m in re.finditer(r'(loadReview|admin.review|review)', content, re.IGNORECASE):
    ctx = content[max(0,m.start()-20):m.start()+60]
    print(f"  pos={m.start()} ctx={ctx!r}")

print("\n=== Last 200 chars before </body> ===")
idx = content.rfind('</body>')
print(repr(content[max(0,idx-300):idx]))

sys.stdout.close()
print("done")
