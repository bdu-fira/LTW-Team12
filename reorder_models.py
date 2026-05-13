import re

file_path = r"c:\Users\Hieu\Downloads\WEB b2\shop\models.py"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# Remove the Seller Models block from the end
seller_block_match = re.search(r'\n# ================= SELLER MODELS =================\n.*', content, flags=re.DOTALL)
if seller_block_match:
    seller_block = seller_block_match.group(0)
    content = content.replace(seller_block, '')
    
    # Insert it right after the imports
    imports_end = content.find('\n\nclass Product')
    if imports_end != -1:
        content = content[:imports_end] + "\n" + seller_block.strip() + "\n\n" + content[imports_end:].lstrip()

# Replace string reference with actual class name for safety
content = content.replace("'SellerProfile'", "SellerProfile")
content = content.replace('"SellerProfile"', "SellerProfile")

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Models reordered.")
