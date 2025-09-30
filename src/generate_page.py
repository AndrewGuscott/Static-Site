import os

from markdown_converter import markdown_to_html_node
from extract_title import extract_title

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    try:
        with open(from_path, 'r') as file:
            markdown_content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{from_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    try:
        with open(template_path, 'r') as file:
            template_content = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{template_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    html_body = markdown_to_html_node(markdown_content).to_html()
    title = extract_title(markdown_content)

    final = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_body).replace('href="/', f'href="{basepath}').replace('src"/', f'src="{basepath}')

    folder = os.path.dirname(dest_path)
    os.makedirs(folder, exist_ok=True)
    with open(dest_path, 'w') as file:
        file.write(final)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    try:
        for content_path in os.listdir(dir_path_content):
            src_path = os.path.join(dir_path_content, content_path)
            if os.path.isdir(src_path):
                sub_dest = os.path.join(dest_dir_path, content_path)
                generate_pages_recursive(src_path, template_path, sub_dest, basepath)
            elif os.path.isfile(src_path) and src_path.endswith(".md"):
                os.makedirs(dest_dir_path, exist_ok=True)
                filename_html = os.path.basename(src_path)[:-3] + ".html"
                dest_file = os.path.join(dest_dir_path, filename_html)
                generate_page(src_path, template_path, dest_file, basepath)
    except FileNotFoundError:
        print(f"Error: Directory not found at '{dir_path_content}'")
    except Exception as e:
        print(f"An error occurred: {e}")
