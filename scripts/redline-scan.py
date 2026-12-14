#!/usr/bin/env python3
"""Pre-publish redline scan.

Scans text files under a directory for things that must not go public:
token/secret patterns, email addresses, and terms from a user-supplied
denylist (client names, company terms, project codenames — whatever you
must never publish).

Standard library only. Exit code 0 = clean, 1 = hits found, 2 = usage error.

Examples:
    python3 scripts/redline-scan.py .
    python3 scripts/redline-scan.py docs/ --denylist ~/my-denylist.txt
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# (label, pattern) — keep patterns specific enough to avoid flagging prose
# that merely talks about secrets.
PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b")),
    ("github-pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("openai-style-key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("bearer-token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{16,}")),
    (
        "secret-assignment",
        re.compile(
            r"(?i)\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret"
            r"|password|passwd|secret)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"
        ),
    ),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]

TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".toml",
    ".html", ".css", ".sh", ".cfg", ".ini", ".csv", ".xml", ".rst",
}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}


def load_denylist(path: Path) -> list[str]:
    terms = []
    for line in path.read_text(encoding="utf-8").splitlines():
        term = line.strip()
        if term and not term.startswith("#"):
            terms.append(term)
    return terms


def iter_files(root: Path):
    if root.is_file():
        yield root
        return
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
            yield path


def scan(root: Path, denylist: list[str]) -> list[tuple[Path, int, str, str]]:
    """Return hits as (file, line_number, label, matched_text)."""
    hits = []
    deny_patterns = [
        (f"denylist:{term}", re.compile(re.escape(term), re.IGNORECASE))
        for term in denylist
    ]
    for path in iter_files(root):
        try:
            lines = path.read_text(encoding="utf-8", errors="strict").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(lines, start=1):
            for label, pattern in PATTERNS + deny_patterns:
                for match in pattern.finditer(line):
                    hits.append((path, lineno, label, match.group(0)))
    return hits


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Scan text files for token/secret patterns, email addresses, and "
            "denylist terms before publishing. Exit 0 = clean, 1 = hits found."
        )
    )
    parser.add_argument("path", nargs="?", default=".", help="file or directory to scan (default: .)")
    parser.add_argument(
        "--denylist",
        metavar="FILE",
        help="file with one forbidden term per line (blank lines and # comments ignored)",
    )
    args = parser.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        parser.error(f"path does not exist: {root}")

    denylist: list[str] = []
    if args.denylist:
        deny_path = Path(args.denylist)
        if not deny_path.is_file():
            parser.error(f"denylist file not found: {deny_path}")
        denylist = load_denylist(deny_path)

    hits = scan(root, denylist)
    if not hits:
        print(f"clean: no redline hits under {root}")
        return 0

    for path, lineno, label, matched in hits:
        shown = matched if len(matched) <= 60 else matched[:57] + "..."
        print(f"{path}:{lineno}: [{label}] {shown}")
    print(f"\n{len(hits)} hit(s) found — do not publish until resolved.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
