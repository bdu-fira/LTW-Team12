import glob

dropdown_link = '                <a href="lucky_spin.html">🎡 Vòng quay may mắn</a>\n'

button_html = '''        <!-- Vòng quay -->
        <button class="button" onclick="window.location.href='lucky_spin.html'" title="Vòng quay may mắn">
            <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="icon"><circle cx="12" cy="12" r="10"></circle><path d="M12 2v20"></path><path d="M2 12h20"></path><path d="M4.93 4.93l14.14 14.14"></path><path d="M19.07 4.93L4.93 19.07"></path></svg>
        </button>
'''

files = glob.glob('templates/*.html')
for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as file:
            content = file.read()
    except Exception as e:
        print(f"Error reading {f}: {e}")
        continue
    
    modified = False

    # 1. Add to dropdown
    # Search for the orders link and insert after it, if lucky spin is not already there
    if '<a href="orders.html">📋 Đơn hàng của tôi</a>' in content and '🎡 Vòng quay may mắn' not in content:
        content = content.replace(
            '<a href="orders.html">📋 Đơn hàng của tôi</a>',
            '<a href="orders.html">📋 Đơn hàng của tôi</a>\n' + dropdown_link
        )
        modified = True

    # 2. Add to navbar button container
    # Some files might have multiple headers, so we replace ALL occurrences.
    if 'id="userMenu"' in content:
        # Check if we are missing the button by searching if 'title="Vòng quay may mắn"' exists anywhere near userMenu
        # It's safer to just split by <div class="user-menu" id="userMenu">
        parts = content.split('<div class="user-menu" id="userMenu">')
        new_content = parts[0]
        for i in range(1, len(parts)):
            if 'Vòng quay may mắn' not in parts[i-1][-200:]:  # Check last 200 chars before userMenu
                new_content += button_html + '<div class="user-menu" id="userMenu">' + parts[i]
                modified = True
            else:
                new_content += '<div class="user-menu" id="userMenu">' + parts[i]
        
        if modified:
            content = new_content
            
    if modified:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f'Updated {f}')
