import re
import sys
import shutil
from pathlib import Path
from markdown_parse import *


PROJECT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = PROJECT_DIR / "static"
CONTENT_DIR = PROJECT_DIR / "content"
DOCS_DIR = PROJECT_DIR / "docs"
TEMPLATE = PROJECT_DIR / "template.html"


def main ():
    basepath = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/")
    print(f"\n # basepath:{basepath}\n")

    copy_static_to_docs(STATIC_DIR, DOCS_DIR)
    generate_pages_recursive(CONTENT_DIR, TEMPLATE, DOCS_DIR, basepath)


def copy_static_to_docs(src: Path, dest: Path):
    if dest.exists():
        shutil.rmtree(Path(dest))

    dest.mkdir()
    if src.is_dir():
        for obj in src.iterdir():
            if obj.is_file():
                shutil.copy2(obj, dest)
            elif obj.is_dir():
                copy_static_to_docs(obj, dest / obj.name)


def generate_pages_recursive(dir_path_content: Path, template_path: Path, dest_dir_path: Path, basepath: Path):
    for subdir in dir_path_content.iterdir():
        src_path = dir_path_content / subdir
        dst_path = dest_dir_path / subdir.name

        if subdir.suffix.lower() == ".md":
            dst_path = dst_path.with_suffix(".html")
            generate_page(src_path, template_path, dst_path, basepath)
        elif subdir.is_dir():
            generate_pages_recursive(src_path, template_path, dst_path, basepath)


def generate_page(from_path: Path, template_path: Path, dest_path: Path, basepath: Path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    markdown = open(from_path).read()
    print(f"\n + file contents:\n{markdown}")
    template = open(template_path).read()

    html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = re.sub("{{ Title }}", title, template)
    template = re.sub("{{ Content }}", html, template)
    template = re.sub('href="/', f'href="{basepath}/', template)
    template = re.sub('src="/', f'src="{basepath}/', template)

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