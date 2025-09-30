import os
import shutil
from copy_directory import copy_files_recursive
from generate_page import generate_pages_recursive

DIR_STATIC = "./static"
DIR_PUBLIC = "./public"

def main():
    if os.path.exists(DIR_PUBLIC):
        shutil.rmtree(DIR_PUBLIC)
    copy_files_recursive(DIR_STATIC, DIR_PUBLIC)
    #generate_page("content/index.md", "template.html", "public/index.html")
    generate_pages_recursive("content", "template.html", "public")

if __name__ == "__main__":
    main()
