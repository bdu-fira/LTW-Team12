import re, sys
sys.stdout = open('scan_output2.txt', 'w', encoding='utf-8')

content = open('templates/admin.html', 'r', encoding='utf-8').read()

# Find showSection function
m = re.search(r'function showSection.*?\n\}', content, re.DOTALL)
if m:
    print("showSection found:")
    print(content[m.start():m.start()+500])
else:
    print("showSection NOT found")
    # Find the script tag start
    idx = content.find('<script>')
    if idx >= 0:
        print(f"\nScript starts at {idx}")
        print(content[idx:idx+300])

# Find the section loaders map
idx = content.find('reviews:loadReviews')
if idx >= 0:
    print(f"\nloaders map context:")
    print(content[max(0,idx-200):idx+200])

sys.stdout.close()
