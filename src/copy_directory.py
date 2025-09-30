import shutil
import os

def copy_files_recursive(src, dst):
    if os.path.exists(src):
        if os.path.exists(dst):
            try:
                shutil.rmtree(dst)
                print(f"Directory {dst} and its contents deleted successfully.")
            except OSError as e:
                print(f"Error: {e.filename} - {e.strerror}.")
        os.makedirs(dst, exist_ok=True)
        print(f"mkdir: {dst}")
        for name in os.listdir(src):
            src_path = os.path.join(src, name)
            dst_path = os.path.join(dst, name)
            if os.path.isfile(src_path):
                shutil.copy(src_path, dst_path)
                print(f"File Copied: {src_path} to {dst_path}")
            elif os.path.isdir(src_path):
                print(f"Copying {src_path} to {dst_path}")
                copy_files_recursive(src_path, dst_path)
