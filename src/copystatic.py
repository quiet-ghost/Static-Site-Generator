import os
import shutil


def copystatic(src, dst):
    if not os.path.exists(dst):
        os.mkdir(dst)
    for entry in sorted(os.listdir(src)):
        src_path = os.path.join(src, entry)
        dst_path = os.path.join(dst, entry)
        if os.path.isfile(src_path):
            shutil.copy(src_path, dst_path)
            print(f"[copystatic] copied {src_path} -> {dst_path}")
        else:
            copystatic(src_path, dst_path)
