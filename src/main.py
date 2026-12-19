import shutil
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = PROJECT_DIR / "static"
PUBLIC_DIR = PROJECT_DIR / "public"

def main ():
    copy_static_to_public(STATIC_DIR, PUBLIC_DIR)


def copy_static_to_public(src: Path, dest: Path):
    if dest.exists():
        shutil.rmtree(Path(dest))

    dest.mkdir()
    print(f"- creating dir at: {dest}")
    if src.is_dir():
        for obj in src.iterdir():
            print(f"+ object: {obj.name}")

            if obj.is_file():
                shutil.copy2(obj, dest)
            elif obj.is_dir():
                copy_static_to_public(obj, dest / obj.name)
        

if __name__ == "__main__":
    main()