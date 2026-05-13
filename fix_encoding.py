import os

files = [
    r"c:\Users\Hieu\Downloads\WEB b2\templates\profile.html",
    r"c:\Users\Hieu\Downloads\WEB b2\templates\lucky_spin.html",
    r"c:\Users\Hieu\Downloads\WEB b2\templates\redeem.html"
]

for filepath in files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if there are corrupted characters
    if "Ă" in content or "âœ" in content or "Ä" in content or "đŸ" in content:
        print(f"Corrupted file found: {filepath}")
        
        # We can try to decode/encode to fix it
        # The text was likely read as cp1252 and written as utf-8
        try:
            fixed_content = content.encode('cp1252').decode('utf-8')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(fixed_content)
            print(f"Fixed {filepath} automatically!")
        except Exception as e:
            print(f"Could not fix automatically: {e}")
            
