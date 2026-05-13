import re
with open('temp_script_clean.js', 'r', encoding='utf-8') as f:
    text = f.read()
print('Backticks count:', text.count('`'))
