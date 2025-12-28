import os
import tempfile
import ctypes

def get_folder_size(folder_path):
    total_size = 0
    file_sizes = []
    for root, _, files in os.walk(folder_path):
        for f in files:
            try:
                file_path = os.path.join(root, f)
                size = os.path.getsize(file_path)
                total_size += size
                file_sizes.append((file_path, size))
            except (FileNotFoundError, PermissionError):
                continue
    return total_size, file_sizes

def format_size(size):
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} TB"

# Path folder
win_temp = r"C:\Windows\Temp"
user_temp = tempfile.gettempdir()
prefetch = r"C:\Windows\Prefetch"

# Recycle Bin
recycle_bin = r"C:\$Recycle.Bin"

folders = [
    ("Windows Temp", win_temp),
    ("%TEMP%", user_temp),
    ("Prefetch", prefetch),
    ("Recycle Bin", recycle_bin)
]

print("=== FOLDER SAMPAH WINDOWS ===")

for name, path in folders:
    if not os.path.exists(path):
        print(f"\n{name}: Folder not found")
        continue

    print(f"\n=== {name} ({path}) ===")
    total_size, file_sizes = get_folder_size(path)
    file_sizes.sort(key=lambda x: x[1], reverse=True)

    print(f"Total size: {format_size(total_size)}\n")
    print("Top 10")
    for file, size in file_sizes[:10]:
        print(f"{format_size(size):>10}  -  {file}")

print("done.")
