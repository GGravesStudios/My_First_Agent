"""
file_io.py — Safe file read/write helpers with incremental output support.

Usage:
    from utils.file_io import append_to_file, write_json, ensure_dir
"""

import json
import os
from datetime import datetime
from pathlib import Path


def ensure_dir(path: str) -> None:
    """Create directory (and parents) if it doesn't exist."""
    Path(path).mkdir(parents=True, exist_ok=True)


def append_to_file(filepath: str, content: str, header: str | None = None) -> None:
    """
    Append content to a file. Creates the file + dirs if they don't exist.
    Optionally prepend a section header.
    """
    ensure_dir(os.path.dirname(filepath))

    with open(filepath, "a", encoding="utf-8") as f:
        if header:
            f.write(f"\n### {header}\n\n")
        f.write(content)
        f.write("\n")

    print(f"  📝 Appended to {filepath}")


def write_json(filepath: str, data: dict | list, indent: int = 2) -> None:
    """Write data as formatted JSON."""
    ensure_dir(os.path.dirname(filepath))

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)

    print(f"  💾 Wrote JSON to {filepath}")


def read_json(filepath: str) -> dict | list:
    """Read and parse a JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def log_task(
    description: str,
    status: str = "✅ Complete",
    details: str = "",
    output_paths: list[str] | None = None,
    log_path: str = "output/task-log.md",
) -> None:
    """
    Append a timestamped entry to the task log.

    Args:
        description: Brief task title.
        status: One of ✅ Complete, ⚠️ Partial, ❌ Failed.
        details: What was done.
        output_paths: List of output file paths.
        log_path: Path to the task log file.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    entry = f"\n## {timestamp} — {description}\n"
    entry += f"- **Status:** {status}\n"

    if details:
        entry += f"- **Details:** {details}\n"

    if output_paths:
        paths = ", ".join(f"`{p}`" for p in output_paths)
        entry += f"- **Output:** {paths}\n"

    append_to_file(log_path, entry)
