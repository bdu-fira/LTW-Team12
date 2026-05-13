import os
import re

template_dir = r"C:\Users\Hieu\Downloads\WEB b2\templates"

css_snippet = '''
        /* From Uiverse.io by akshat-patel28 */ 
        .button-container {
            display: flex;
            background: linear-gradient(135deg, #ec489a, #6366f1);
            height: 58px;
            padding: 0 24px;
            gap: 25px;
            align-items: center;
            border-radius: 29px;
            box-shadow: 0 4px 15px rgba(236, 72, 154, 0.3);
        }

        .button {
            outline: 0 !important;
            border: 0 !important;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background-color: transparent;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
            transition: all ease-in-out 0.3s;
            cursor: pointer;
        }

        .button:hover {
            transform: translateY(-3px);
            background-color: rgba(255,255,255,0.2);
        }

        .icon {
            font-size: 26px;
        }
'''

nav_snippet = '''<div class="button-container">
        <!-- Trang chủ -->
        <button class="button" onclick="window.location.href='index.html'" title="Trang chủ">
            <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 1024 1024" fill="currentColor" class="icon"><path d="M946.5 505L560.1 118.8l-25.9-25.9a31.5 31.5 0 0 0-44.4 0L77.5 505a63.9 63.9 0 0 0-18.8 46c.4 35.2 29.7 63.3 64.9 63.3h42.5V940h691.8V614.3h43.4c17.1 0 33.2-6.7 45.3-18.8a63.6 63.6 0 0 0 18.7-45.3c0-17-6.7-33.1-18.8-45.2zM568 868H456V664h112v204zm217.9-325.7V868H632V640c0-22.1-17.9-40-40-40H432c-22.1 0-40 17.9-40 40v228H238.1V542.3h-96l370-369.7 23.1 23.1L882 542.3h-96.1z"></path></svg>
        </button>
        <!-- Sản phẩm -->
        <button class="button" onclick="window.location.href='products.html'" title="Sản phẩm">
            <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 24 24" stroke-width="2" fill="none" stroke="currentColor" class="icon"><path d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" stroke-linejoin="round" stroke-linecap="round"></path></svg>
        </button>
        <!-- Đơn hàng -->
        <button class="button" onclick="window.location.href='orders.html'" title="Đơn hàng">
            <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 24 24" stroke-width="2" fill="none" stroke="currentColor" class="icon"><path d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"></path></svg>
        </button>
        <!-- Giỏ hàng -->
        <button class="button" onclick="window.location.href='cart.html'" title="Giỏ hàng" style="position:relative;">
            <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 24 24" stroke-width="2" fill="none" stroke="currentColor" class="icon"><circle r="1" cy="21" cx="9"></circle><circle r="1" cy="21" cx="20"></circle><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path></svg>
            <span id="cart-count" class="cart-badge" style="position:absolute; top:-2px; right:-2px; margin:0; font-size:10px; padding:2px 5px; background:white; color:#ec489a;">0</span>
        </button>
        <!-- Tài khoản -->
        <div class="user-menu" id="userMenu">
            <button class="button" title="Tài khoản">
                <svg xmlns="http://www.w3.org/2000/svg" width="1em" height="1em" viewBox="0 0 24 24" fill="currentColor" class="icon"><path d="M12 2.5a5.5 5.5 0 0 1 3.096 10.047 9.005 9.005 0 0 1 5.9 8.181.75.75 0 1 1-1.499.044 7.5 7.5 0 0 0-14.993 0 .75.75 0 0 1-1.5-.045 9.005 9.005 0 0 1 5.9-8.18A5.5 5.5 0 0 1 12 2.5ZM8 8a4 4 0 1 0 8 0 4 4 0 0 0-8 0Z"></path></svg>
            </button>
            <div class="dropdown" id="dropdown" style="top: 130%; right: 0;">
                <div style="padding: 12px 16px; border-bottom: 1px solid #f1f5f9; text-align: center; color: #ec489a; font-weight: 700; cursor:pointer;" id="userName" onclick="if(this.innerText.includes('Đăng nhập')) window.location.href='login.html'">🔑 Đăng nhập</div>
                <a href="profile.html">👤 Thông tin cá nhân</a>
                <a href="orders.html">📋 Đơn hàng của tôi</a>
                <a href="admin.html" id="adminLink" style="display:none;color:#6366f1;font-weight:600;">⚡ Quản trị Admin</a>
                <a href="#" onclick="logout()">🚪 Đăng xuất</a>
            </div>
        </div>
    </div>'''

for filename in os.listdir(template_dir):
    if filename.endswith('.html') and filename != 'index.html':
        filepath = os.path.join(template_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # skip if already modified
        if 'Uiverse.io by akshat-patel28' in content:
            print(f'Skipped {filename} (already has CSS)')
            continue

        # insert CSS before </style>
        if '</style>' in content:
            content = content.replace('</style>', css_snippet + '\n    </style>')
        else:
            print(f'No </style> found in {filename}')

        # replace <nav>...</nav> with nav_snippet
        # regex for <nav> to </nav>
        new_content = re.sub(r'<nav>.*?</nav>', nav_snippet, content, flags=re.DOTALL)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f'Updated {filename}')
