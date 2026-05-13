import os, shutil
from pathlib import Path

media_dir = Path(r'C:\Users\Hieu\.gemini\antigravity\brain\488a7b60-7243-4685-b975-86daf3fa5f7e\.tempmediaStorage')
out_dir = Path(r'C:\Users\Hieu\Downloads\WEB b2\baocao\screenshots')
out_dir.mkdir(exist_ok=True)

# Get all PNGs sorted by modified time (newest first)
pngs = sorted(media_dir.glob('*.png'), key=lambda f: f.stat().st_mtime, reverse=True)

print(f"Total PNGs: {len(pngs)}")
print("Newest 10:")
for i, f in enumerate(pngs[:10]):
    size_kb = f.stat().st_size // 1024
    print(f"  {i+1}. {f.name} ({size_kb} KB)")
