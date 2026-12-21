import json
import os
import shutil
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
SITE = DIST / "site"


def main():
    SITE.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "web" / "index.html", SITE / "index.html")
    revision = os.environ.get("GITHUB_SHA", "local")
    (SITE / "build.json").write_text(
        json.dumps({"revision": revision}, indent=2) + "\n", encoding="utf-8"
    )
    with ZipFile(DIST / "task-manager.zip", "w", compression=ZIP_DEFLATED) as archive:
        archive.write(ROOT / "src" / "task_manager.py", "task_manager.py")
        archive.write(SITE / "index.html", "web/index.html")
        archive.write(SITE / "build.json", "web/build.json")
    print("Build artifact:", DIST / "task-manager.zip")
    print("Web build:", SITE)


if __name__ == "__main__":
    main()
