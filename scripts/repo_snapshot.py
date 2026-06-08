#!/usr/bin/env python3
"""Create a lightweight snapshot of a local repository for roadmap generation.

This script prints:
- a limited-depth file tree
- common project files that exist
- likely technologies based on filenames

It does not modify files.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Iterable

IGNORE_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
    "__pycache__", ".pytest_cache", ".mypy_cache", ".idea", ".vscode",
    "target", "coverage", ".turbo"
}

COMMON_FILES = [
    "README.md", "package.json", "pyproject.toml", "requirements.txt", "Pipfile",
    "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "Dockerfile",
    "docker-compose.yml", "Makefile", "tsconfig.json", "vite.config.ts",
    "next.config.js", "pytest.ini", ".github/workflows"
]

TECH_HINTS = {
    "package.json": "JavaScript/TypeScript project",
    "tsconfig.json": "TypeScript",
    "vite.config.ts": "Vite",
    "next.config.js": "Next.js",
    "pyproject.toml": "Python project",
    "requirements.txt": "Python dependencies",
    "Cargo.toml": "Rust project",
    "go.mod": "Go project",
    "pom.xml": "Java/Maven project",
    "build.gradle": "Java/Kotlin Gradle project",
    "Dockerfile": "Docker",
    ".github/workflows": "GitHub Actions CI/CD",
}


def should_ignore(path: Path) -> bool:
    return any(part in IGNORE_DIRS for part in path.parts)


def walk_tree(root: Path, max_depth: int) -> Iterable[str]:
    root = root.resolve()
    yield f"{root.name}/"
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        rel = current_path.relative_to(root)
        depth = 0 if str(rel) == "." else len(rel.parts)
        dirs[:] = sorted(d for d in dirs if d not in IGNORE_DIRS)
        files = sorted(files)
        if depth >= max_depth:
            dirs[:] = []
            continue
        indent = "  " * (depth + 1)
        for d in dirs:
            yield f"{indent}{d}/"
        for f in files:
            yield f"{indent}{f}"


def exists(root: Path, item: str) -> bool:
    return (root / item).exists()


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a lightweight repository snapshot.")
    parser.add_argument("path", nargs="?", default=".", help="Path to repository root")
    parser.add_argument("--max-depth", type=int, default=3, help="Maximum tree depth to print")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Path is not a directory: {root}")

    print("# Repository Snapshot")
    print(f"Root: {root}")
    print("\n## File Tree")
    for line in walk_tree(root, args.max_depth):
        print(line)

    print("\n## Common Files Found")
    found = []
    for item in COMMON_FILES:
        if exists(root, item):
            found.append(item)
            print(f"- {item}")
    if not found:
        print("- No common project files detected from the default list.")

    print("\n## Technology Hints")
    hints = [hint for item, hint in TECH_HINTS.items() if exists(root, item)]
    if hints:
        for hint in sorted(set(hints)):
            print(f"- {hint}")
    else:
        print("- No strong technology hints detected.")


if __name__ == "__main__":
    main()
