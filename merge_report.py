"""
Script ghep 4 file markdown thanh 1 file bao cao hoan chinh
"""
import os

parts = [
    r'C:\Users\Hieu\Downloads\WEB b2\baocao\BaoCao_ToolShop_P1.md',
    r'C:\Users\Hieu\Downloads\WEB b2\baocao\BaoCao_ToolShop_P2.md',
    r'C:\Users\Hieu\Downloads\WEB b2\baocao\BaoCao_ToolShop_P3.md',
    r'C:\Users\Hieu\Downloads\WEB b2\baocao\BaoCao_ToolShop_P4.md',
]

out_path = r'C:\Users\Hieu\Downloads\WEB b2\baocao\BaoCao_ToolShop_FINAL.md'

with open(out_path, 'w', encoding='utf-8') as out:
    for i, part_path in enumerate(parts):
        with open(part_path, 'r', encoding='utf-8') as f:
            out.write(f.read())
        if i < len(parts) - 1:
            out.write('\n\n---\n\n')

print(f"Da ghep thanh: {out_path}")
size = os.path.getsize(out_path)
print(f"Kich thuoc file: {size:,} bytes ({size/1024:.1f} KB)")
