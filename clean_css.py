import os
import re

template_dir = r"C:\Users\Hieu\Downloads\WEB b2\templates"

for filename in os.listdir(template_dir):
    if filename.endswith('.html'):
        filepath = os.path.join(template_dir, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove old nav CSS block
        # Regex to match nav { ... } and nav a { ... } etc.
        # This might be tricky, so let's just do simple replacements
        content = re.sub(r'nav\s*\{[^}]*\}', '', content)
        content = re.sub(r'nav\s+a\s*\{[^}]*\}', '', content)
        content = re.sub(r'nav\s+a::after\s*\{[^}]*\}', '', content)
        content = re.sub(r'nav\s+a:hover::after\s*\{[^}]*\}', '', content)
        content = re.sub(r'nav\s+a:hover\s*\{[^}]*\}', '', content)
        
        # Clean up empty lines
        content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'Cleaned old nav CSS in {filename}')
