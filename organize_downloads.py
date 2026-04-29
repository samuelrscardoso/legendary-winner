#!/usr/bin/env python3
"""Organize a downloads folder by sorting files into subdirectories by type."""

import os
import shutil
import argparse
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".ico", ".tiff", ".heic"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm", ".m4v", ".mpeg"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a", ".opus"},
    "Documents": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".ods", ".odp", ".txt", ".rtf", ".csv"},
    "Archives": {".zip", ".tar", ".gz", ".bz2", ".xz", ".rar", ".7z", ".tgz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".xml", ".yaml", ".yml", ".sh", ".bat", ".c", ".cpp", ".h", ".java", ".go", ".rs", ".rb", ".php"},
    "Executables": {".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"},
    "Fonts": {".ttf", ".otf", ".woff", ".woff2", ".eot"},
}


def get_category(suffix: str) -> str:
    suffix = suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Other"


def organize(downloads_path: Path, dry_run: bool = False) -> None:
    if not downloads_path.exists():
        print(f"Error: '{downloads_path}' does not exist.")
        return

    moved = 0
    skipped = 0

    for item in sorted(downloads_path.iterdir()):
        if item.is_dir():
            skipped += 1
            continue

        category = get_category(item.suffix)
        dest_dir = downloads_path / category
        dest = dest_dir / item.name

        if dest == item:
            skipped += 1
            continue

        print(f"{'[dry-run] ' if dry_run else ''}{'Moving'}: {item.name} -> {category}/")

        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            # Avoid overwriting: append a counter if destination exists
            counter = 1
            while dest.exists():
                stem = item.stem
                dest = dest_dir / f"{stem}_{counter}{item.suffix}"
                counter += 1
            shutil.move(str(item), str(dest))

        moved += 1

    print(f"\nDone. {moved} file(s) moved, {skipped} item(s) skipped.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize a downloads folder by file type.")
    parser.add_argument(
        "path",
        nargs="?",
        default=str(Path.home() / "Downloads"),
        help="Path to the folder to organize (default: ~/Downloads)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview what would be moved without making any changes",
    )
    args = parser.parse_args()

    organize(Path(args.path), dry_run=args.dry_run)


if __name__ == "__main__":
    main()
