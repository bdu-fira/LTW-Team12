import re

path = 'templates/index.html'
content = open(path, 'r', encoding='utf-8').read()

# 1. Add onclick to filter-icon
old_filter = 'id="filter-icon">'
new_filter = 'id="filter-icon" onclick="toggleFilterDropdown()" style="cursor:pointer;" title="Lọc theo danh mục">'
if old_filter in content:
    content = content.replace(old_filter, new_filter, 1)
    print("Filter icon onclick: DONE")
else:
    print("Filter icon not found, trying alt...")
    # try without >
    old_filter2 = 'id="filter-icon"'
    if old_filter2 in content:
        content = content.replace(old_filter2, 'id="filter-icon" onclick="toggleFilterDropdown()" style="cursor:pointer;" title="Lọc theo danh mục"', 1)
        print("Filter icon onclick (alt): DONE")
    else:
        print("ERROR: filter-icon not found at all")

# 2. Add filter dropdown + CSS after </div>\n    </div>\n    <div class="button-container">
# Find the poda closing and button-container
target = '      </div>\n    </div>\n    <div class="button-container">'
# Try CRLF version
target_crlf = '      </div>\r\n    </div>\r\n    <div class="button-container">'

filter_panel = '''      </div>
    </div>
    <!-- Filter Dropdown Panel -->
    <div id="filter-dropdown" style="display:none; position:absolute; top:80px; left:50%; transform:translateX(-50%); background:rgba(10,10,20,0.97); border:1px solid rgba(124,109,250,0.5); border-radius:14px; padding:14px 18px; z-index:1500; min-width:220px; backdrop-filter:blur(16px); box-shadow:0 8px 32px rgba(0,0,0,0.6);">
        <div style="font-size:0.72rem; color:#a099d8; font-weight:700; margin-bottom:10px; text-transform:uppercase; letter-spacing:1.5px;">Lọc theo danh mục</div>
        <div style="display:flex; flex-direction:column; gap:6px;">
            <button onclick="filterByCategory('')" class="filter-drop-btn">🔍 Tất cả sản phẩm</button>
            <button onclick="filterByCategory('but')" class="filter-drop-btn">✏️ Bút viết</button>
            <button onclick="filterByCategory('vo')" class="filter-drop-btn">📓 Vở / Giấy</button>
            <button onclick="filterByCategory('dungcu')" class="filter-drop-btn">📐 Dụng cụ học tập</button>
            <button onclick="filterByCategory('maytinh')" class="filter-drop-btn">🖩 Máy tính</button>
            <button onclick="filterByCategory('vanphong')" class="filter-drop-btn">🗂️ Văn phòng phẩm</button>
        </div>
    </div>
    <div class="button-container">'''

replaced = False
if target_crlf in content:
    content = content.replace(target_crlf, filter_panel, 1)
    replaced = True
    print("Filter dropdown (CRLF): DONE")
elif target in content:
    content = content.replace(target, filter_panel, 1)
    replaced = True
    print("Filter dropdown (LF): DONE")
else:
    # Find by searching for the pattern
    idx = content.find('    </div>\n    <div class="button-container">')
    idx2 = content.find('    </div>\r\n    <div class="button-container">')
    print(f"LF idx={idx}, CRLF idx={idx2}")
    if idx2 >= 0:
        old_chunk = content[idx2-10:idx2+50]
        print(repr(old_chunk))

# 3. Add CSS for filter-drop-btn before </style>
css = '''
        .filter-drop-btn {
            background: rgba(124,109,250,0.1);
            border: 1px solid rgba(124,109,250,0.25);
            color: #e8e8f0;
            border-radius: 8px;
            padding: 7px 12px;
            cursor: pointer;
            font-size: 0.85rem;
            text-align: left;
            transition: all 0.2s;
            width: 100%;
        }
        .filter-drop-btn:hover {
            background: rgba(124,109,250,0.3);
            border-color: rgba(124,109,250,0.6);
            transform: translateX(3px);
        }'''

style_end = '</style>\n</head>'
style_end_crlf = '</style>\r\n</head>'
if style_end_crlf in content:
    content = content.replace(style_end_crlf, css + '\r\n    </style>\r\n</head>', 1)
    print("CSS (CRLF): DONE")
elif style_end in content:
    content = content.replace(style_end, css + '\n    </style>\n</head>', 1)
    print("CSS (LF): DONE")
else:
    # try without newlines
    if '</style>' in content:
        idx = content.rfind('</style>')
        content = content[:idx] + css + '\n        </style>' + content[idx+8:]
        print("CSS (fallback): DONE")

# 4. Add JS toggleFilterDropdown before searchProduct function
old_search_fn = '    function searchProduct() {'
new_search_fn = '''    function toggleFilterDropdown() {
        const panel = document.getElementById('filter-dropdown');
        if (panel.style.display === 'none' || panel.style.display === '') {
            panel.style.display = 'block';
        } else {
            panel.style.display = 'none';
        }
    }

    function searchProduct() {'''

if old_search_fn in content:
    content = content.replace(old_search_fn, new_search_fn, 1)
    print("toggleFilterDropdown JS: DONE")
else:
    print("searchProduct function not found")

# 5. Close filter dropdown when clicking outside
old_window_click = '    window.onclick = function(event) {'
new_window_click = '''    window.onclick = function(event) {
        const filterPanel = document.getElementById('filter-dropdown');
        if (filterPanel && !event.target.closest('#filter-icon') && !event.target.closest('#filter-dropdown')) {
            filterPanel.style.display = 'none';
        }'''
if old_window_click in content:
    content = content.replace(old_window_click, new_window_click, 1)
    print("Window click: DONE")

open(path, 'w', encoding='utf-8').write(content)
print("\nAll done. File saved.")
