import os
import shutil

from copystatic import copystatic


def main():
    if os.path.exists("public"):
        shutil.rmtree("public")
    copystatic("static", "public")


if __name__ == "__main__":
    main()
