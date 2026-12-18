import os
import shutil
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DIST_DIR = os.path.join(BASE_DIR, 'dist')
EXE_NAME = 'Dpc-19'
ITEMS_TO_COPY = ['plugin', 'log', 'logo.ico', 'package.dpc', 'reading.txt', 'after.txt', 'dll']

script_path = os.path.join(BASE_DIR, 'ide.py')
icon_path = os.path.join(BASE_DIR, 'logo.ico')

cmd = [
    sys.executable, '-m', 'PyInstaller',
    '--onedir',
    '--noconsole',
    '--icon', icon_path,
    '--name', EXE_NAME,
    '--contents-directory', 'dpcvar',
    '--distpath', DIST_DIR,
    script_path,
]

try:
    subprocess.run(cmd, check=True, cwd=BASE_DIR)
except subprocess.CalledProcessError as e:
    print(f"An error occurred: {e}")

dst_dir = os.path.join(DIST_DIR, EXE_NAME)
os.makedirs(dst_dir, exist_ok=True)

for item in ITEMS_TO_COPY:
    src_path = os.path.join(BASE_DIR, item)
    dst_path = os.path.join(dst_dir, item)
    if os.path.exists(dst_path):
        if os.path.isdir(dst_path):
            shutil.rmtree(dst_path)
        else:
            os.remove(dst_path)
    if os.path.isdir(src_path):
        shutil.copytree(src_path, dst_path)
    elif os.path.isfile(src_path):
        shutil.copy2(src_path, dst_path)

print("复制完成")
