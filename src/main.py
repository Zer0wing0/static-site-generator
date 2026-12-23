import re
import shutil
from pathlib import Path
from markdown_parse import *


PROJECT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = PROJECT_DIR / "static"
CONTENT_DIR = PROJECT_DIR / "content"
PUBLIC_DIR = PROJECT_DIR / "public"
TEMPLATE = PROJECT_DIR / "template.html"


def main ():
    copy_static_to_public(STATIC_DIR, PUBLIC_DIR)
    generate_pages_recursive(CONTENT_DIR, TEMPLATE, PUBLIC_DIR)
    #generate_page(FROM, TEMPLATE, DEST)


def copy_static_to_public(src: Path, dest: Path):
    if dest.exists():
        shutil.rmtree(Path(dest))

    dest.mkdir()
    if src.is_dir():
        for obj in src.iterdir():
            if obj.is_file():
                shutil.copy2(obj, dest)
            elif obj.is_dir():
                copy_static_to_public(obj, dest / obj.name)


def generate_pages_recursive(dir_path_content: Path, template_path: Path, dest_dir_path: Path):
    for subdir in dir_path_content.iterdir():
        src_path = dir_path_content / subdir
        dst_path = dest_dir_path / subdir.name

        if subdir.suffix.lower() == ".md":
            dst_path = dst_path.with_suffix(".html")
            generate_page(src_path, template_path, dst_path)
        elif subdir.is_dir():
            generate_pages_recursive(src_path, template_path, dst_path)


def generate_page(from_path: Path, template_path: Path, dest_path: Path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    markdown = open(from_path).read()
    print(f"\n + file contents:\n{markdown}")
    template = open(template_path).read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = re.sub("{{ Title }}", title, template)
    template = re.sub("{{ Content }}", html, template)

    dest_path.parent.mkdir(parents=True, exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(template)


def extract_title(markdown: str) -> str:
    match = re.search(r"^#\s+(.+)$", markdown, flags=re.MULTILINE)

    if not match:
        raise ValueError("No title found")

    return match.group(1).strip()


if __name__ == "__main__":
    main()