import os
import re

dir_path = r"c:\Users\Hieu\Downloads\WEB b2\templates"
for filename in os.listdir(dir_path):
    if filename.endswith(".html"):
        file_path = os.path.join(dir_path, filename)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        if 'id="adminLink"' in content and 'id="sellerLink"' not in content:
            new_nav = '<a href="seller_dashboard.html" id="sellerLink" style="display:none;color:#10b981;font-weight:600;">🏪 Kênh Người Bán</a>\n                <a href="admin.html" id="adminLink"'
            content = content.replace('<a href="admin.html" id="adminLink"', new_nav)
            
            # also update the JS to show sellerLink if logged in
            # We don't have is_seller in user info right now, but wait!
            # If they are logged in, we can always show "Kênh Người Bán" and let the page handle registration vs dashboard.
            # So I will just show it for ALL logged-in users.
            
            # Update checkToken logic
            js_patch = """
                    document.getElementById('adminLink').style.display = data.is_staff ? 'block' : 'none';
                    if(document.getElementById('sellerLink')) document.getElementById('sellerLink').style.display = 'block';
            """
            content = re.sub(r"document\.getElementById\('adminLink'\)\.style\.display = data\.is_staff \? 'block' : 'none';", js_patch.strip(), content)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            print("Patched nav in", filename)
