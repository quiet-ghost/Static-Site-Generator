import os
import shutil
import sys

from copystatic import copystatic
from generate_pages import generate_pages_recursive

dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)
    copystatic(dir_path_static, dir_path_docs)
    generate_pages_recursive(dir_path_content, template_path, dir_path_docs, basepath)


if __name__ == "__main__":
    main()
