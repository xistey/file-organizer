import os
import shutil
from pathlib import Path

EXTENSIONS = {
    'Images': ['.jpg','.jpeg','.png','.gif','.bmp','.svg','.webp'],
    'Documents': ['.pdf','.doc','.docx','.txt','.md','.csv','.xlsx','.pptx'],
    'Audio': ['.mp3','.wav','.flac','.aac','.ogg'],
    'Video': ['.mp4','.avi','.mkv','.mov','.wmv'],
    'Archives': ['.zip','.tar','.gz','.rar','.7z'],
    'Code': ['.py','.js','.ts','.html','.css','.java','.go','.rs'],
}

def organize(dir_path):
    path = Path(dir_path)
    if not path.exists(): print(f"Directory not found: {dir_path}"); return
    for item in path.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            for folder, exts in EXTENSIONS.items():
                if ext in exts:
                    dest = path / folder
                    dest.mkdir(exist_ok=True)
                    shutil.move(str(item), str(dest / item.name))
                    print(f"Moved: {item.name} -> {folder}/")
                    break

if __name__ == '__main__':
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else '.'
    organize(path)