import os, shutil
from pathlib import Path

media_dir = Path(r'C:\Users\Hieu\.gemini\antigravity\brain\488a7b60-7243-4685-b975-86daf3fa5f7e\.tempmediaStorage')
out_dir = Path(r'C:\Users\Hieu\Downloads\WEB b2\baocao\screenshots')
out_dir.mkdir(exist_ok=True)

pngs = sorted(media_dir.glob('*.png'), key=lambda f: f.stat().st_mtime, reverse=True)

# Copy 8 largest screenshots (likely to be full-page screenshots)
large = sorted(pngs[:20], key=lambda f: f.stat().st_size, reverse=True)[:8]

names = [
    'E1_Trang_chu',
    'E2_Dang_nhap', 
    'E3_Vong_quay',
    'E4_Admin_Dashboard',
    'E5_Admin_Chat',
    'E6_San_pham',
    'E7_Gio_hang',
    'E8_Ho_so',
]

for i, f in enumerate(large):
    dest = out_dir / f'{names[i]}.png'
    shutil.copy2(f, dest)
    print(f"Copied: {f.name} ({f.stat().st_size//1024}KB) -> {dest.name}")

print(f"\nDone! {len(large)} screenshots copied to {out_dir}")
