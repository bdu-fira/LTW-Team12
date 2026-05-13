with open('templates/admin.html', encoding='utf-8') as f:
    content = f.read()

marker = 'id="loginScreen"'
first = content.find(marker)
second = content.find(marker, first + len(marker))

if second == -1:
    print('Only one loginScreen found - no duplicate!')
else:
    # Find start of second loginScreen div tag
    tag_start = content.rfind('<div', 0, second)
    before = content[:tag_start]
    after = content[tag_start:]
    result = before + after
    # But we need to remove from first loginScreen to just before second
    # Actually: keep everything before first loginScreen (head+style)
    # then skip to second loginScreen
    first_tag = content.rfind('<div', 0, first)
    result = content[:first_tag] + content[tag_start:]
    with open('templates/admin.html', 'w', encoding='utf-8') as f:
        f.write(result)
    print(f'Done. Removed {tag_start - first_tag} chars. New size: {len(result)}')
