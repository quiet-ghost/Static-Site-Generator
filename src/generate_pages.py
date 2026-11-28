import os

from generate_page import generate_page


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):

    for root, dirs, files in os.walk(dir_path_content):
        for file in files:
            if file.endswith(".md"):
                content_file_path = os.path.join(root, file)
                relative_path = os.path.relpath(content_file_path, dir_path_content)
                dest_file_path = os.path.join(
                    dest_dir_path, relative_path.replace(".md", ".html")
                )
                dest_file_dir = os.path.dirname(dest_file_path)

                if not os.path.exists(dest_file_dir):
                    os.makedirs(dest_file_dir)

                generate_page(content_file_path, template_path, dest_file_path, basepath)
