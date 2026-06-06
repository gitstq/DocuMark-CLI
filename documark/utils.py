"""Utility functions for DocuMark-CLI."""

import os


def detect_file_type(file_path: str) -> str:
    """Detect the MIME-like type of a file based on extension."""
    _, ext = os.path.splitext(file_path)
    return ext.lower()


def ensure_output_path(input_path: str, output_dir: str, target_ext: str = ".md") -> str:
    """Generate output file path from input path and output directory."""
    base = os.path.basename(input_path)
    name, _ = os.path.splitext(base)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        return os.path.join(output_dir, name + target_ext)
    return os.path.join(os.path.dirname(input_path) or ".", name + target_ext)


def read_file_content(file_path: str) -> str:
    """Read file content with automatic encoding detection."""
    encodings = ["utf-8", "utf-8-sig", "gbk", "gb2312", "gb18030", "shift-jis", "latin-1"]
    for enc in encodings:
        try:
            with open(file_path, "r", encoding=enc) as f:
                return f.read()
        except (UnicodeDecodeError, UnicodeError):
            continue
    # Fallback: read with errors ignored
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def write_file_content(file_path: str, content: str) -> None:
    """Write content to file with proper encoding."""
    os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)


def count_lines(text: str) -> int:
    """Count lines in text."""
    return len(text.split("\n"))


def format_file_size(path: str) -> str:
    """Get human-readable file size."""
    size = os.path.getsize(path)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def glob_files(root_dir: str, extensions: set[str]) -> list[str]:
    """Recursively find all files with given extensions."""
    matches = []
    for dirpath, _, filenames in os.walk(root_dir):
        # Skip hidden directories
        if any(part.startswith(".") for part in dirpath.split(os.sep)):
            continue
        for f in filenames:
            _, ext = os.path.splitext(f)
            if ext.lower() in extensions:
                matches.append(os.path.join(dirpath, f))
    return sorted(matches)