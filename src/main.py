import os
import shutil

from copystatic import copystatic
from generate_pages import generate_pages_recursive


def main():
    if os.path.exists("public"):
        shutil.rmtree("public")
    copystatic("static", "public")
    generate_pages_recursive("content", "template.html", "public")


if __name__ == "__main__":
    main()
