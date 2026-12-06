from pathlib import Path

SOURCE = Path.home() / "Desktop" / "ai_tech" / "demo"
DRY_RUN = False

RULES = {
    "图片": [".png",".jpg",".jpeg",".gif",".webp"],
    "文档": [".pdf",".docx",".txt",".md"],
    "表格": [".xlsx",".xls",".csv"],
    "压缩包": [".zip",".rar",".7z"],
}

if not SOURCE.exists():
    print("找不到文件夹:", SOURCE)
    raise SystemExit

files = [f for f in SOURCE.iterdir() if f.is_file()]
print(f"在{SOURCE}里找到{len(files)}个文件")
print("-" * 40)

moved = 0

for f in files:
    ext = f.suffix.lower()
    folder = None

    for name,exts in RULES.items():
        if ext in exts:
            folder = name
            break

    if folder is None:
        print(f"[跳过] {f.name} 不认识的后缀 {ext}")
        continue

    target_dir = SOURCE / folder
    target = target_dir / f.name

    if target.exists():
        print(f"[跳过] {f.name} 目标里已有同名文件")
        continue

    if DRY_RUN:
        print(f"[预览] {f.name} -> {folder}/")
    else:
        target_dir.mkdir(exist_ok=True)
        f.rename(target)
        print(f"[移动] {f.name} -> {folder}/")

    moved += 1

print("-" * 40)
print(f"{'预览' if DRY_RUN else '实际'}处理了 {moved} 个文件")