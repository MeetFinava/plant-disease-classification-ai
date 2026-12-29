"""Zip the code needed to train on Colab or Kaggle (no data, no weights).

Usage: python ml/make_colab_bundle.py
"""

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "leafcheck-train.zip"


def main():
    files = sorted((ROOT / "ml").glob("*.py")) + sorted((ROOT / "backend" / "app").glob("*.py"))
    with zipfile.ZipFile(TARGET, "w", zipfile.ZIP_DEFLATED) as bundle:
        for path in files:
            bundle.write(path, path.relative_to(ROOT).as_posix())
    print(f"wrote {TARGET} ({len(files)} files, {TARGET.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
